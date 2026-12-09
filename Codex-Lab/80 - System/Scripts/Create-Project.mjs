import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const system = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const vault = path.dirname(system);
const rules = JSON.parse(await fs.readFile(path.join(system, 'Schemas', 'Workspace Rules.json'), 'utf8'));
const projects = path.join(vault, '30 - Projects');

async function stat(target) {
  return fs.lstat(target).catch(error => {
    if (error.code === 'ENOENT') return null;
    throw error;
  });
}

async function check(target, kind) {
  const entry = await stat(target);
  if (!entry) return false;
  const correctType = kind === 'directory' ? entry.isDirectory() : entry.isFile();
  if (!correctType || entry.isSymbolicLink() || path.relative(target, await fs.realpath(target))) {
    throw Error('Path conflict: ' + target);
  }
  return true;
}

async function checkIssuedId(folder, id, ownRoot) {
  if (!(await check(folder, 'directory'))) return;
  for (const entry of await fs.readdir(folder, { withFileTypes: true })) {
    const target = path.join(folder, entry.name);
    if (target === ownRoot) continue;
    if (entry.isSymbolicLink()) throw Error('Cannot verify identifier through link: ' + target);
    if (entry.isDirectory()) {
      if (entry.name.toUpperCase() === id) throw Error('Previously issued ID: ' + target);
      await checkIssuedId(target, id, ownRoot);
    } else if (entry.name.match(/\.md$/i)) {
      const content = await fs.readFile(target, 'utf8');
      const header = content.match(/^\uFEFF?---\r?\n([\s\S]*?)\r?\n---/)?.[1]
        ?? content.match(/^---\r?\n([\s\S]*?)\r?\n---/)?.[1];
      if (header && new RegExp('^id:\\s*["\']?' + id + '["\']?\\s*$', 'im').test(header)) {
        throw Error('Previously issued ID: ' + target);
      }
    }
  }
}

export async function createProject({ id, name, type, environment, modules = [], dryRun = false }) {
  // 운영 활성화 승인 전에는 공개 함수와 CLI 모두 운영 프로젝트 쓰기를 차단한다.
  if (environment === 'production' && !dryRun) throw Error('운영 활성화 승인 전입니다. production 프로젝트를 생성할 수 없습니다.');
  if (!/^PRJ-(?!0000)[0-9]{4}$/.test(id ?? '')) throw Error('Expected PRJ-0001 to PRJ-9999');
  if (typeof name !== 'string' || !name.trim() || name !== name.trim() ||
      /[<>:"/\\|?*\x00-\x1f]|[. ]$/.test(name) ||
      /^(CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])(?:\.|$)/i.test(name)) {
    throw Error('Invalid Windows project name');
  }
  if (!rules.projectTypes.includes(type) || !rules.environments.includes(environment) ||
      !Array.isArray(modules) || modules.some(module => !rules.modules.includes(module)) ||
      new Set(modules).size !== modules.length) throw Error('Invalid type, environment or module');
  if (!(await check(projects, 'directory'))) throw Error('Projects directory missing');
  const project = path.join(projects, id);
  const input = { id, name, type, environment, modules: rules.modules.filter(module => modules.includes(module)) };
  const manifest = path.join(project, '.project-creation.json');
  const lock = path.join(project, '.project-creation.lock');
  const local = new Date();
  const created = new Date(local - local.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  const planned = ['.project-creation.json', 'Records', ...input.modules, id + ' - Project.md', id + ' - Dashboard.md', '.project-created'];
  let completed = [];

  async function inspect(newRoot = false) {
    if (!await check(project, 'directory') || newRoot) return null;
    if (!await check(manifest, 'file')) throw Error('Unmanaged project directory: ' + project);
    const prior = JSON.parse(await fs.readFile(manifest, 'utf8'));
    if (JSON.stringify(prior.input) !== JSON.stringify(input)) throw Error('Existing project has different inputs');
    if (!/^\d{4}-\d{2}-\d{2}$/.test(prior.created)) throw Error('Invalid manifest date');
    return { ...prior, complete: await check(path.join(project, '.project-created'), 'file') };
  }

  async function compare(prior) {
    const tokens = { id, name, environment, created: prior?.created ?? created,
      nameJson: JSON.stringify(name), typeJson: JSON.stringify(type), modulesJson: JSON.stringify(input.modules) };
    const outputs = [];
    for (const item of planned.slice(1, -1)) {
      const target = path.join(project, item);
      const template = item.endsWith('.md') ? item.slice(id.length + 3) : null;
      const body = template ? (await fs.readFile(path.join(system, 'Templates', template === 'Dashboard.md' ? 'Project Dashboard.md' : template), 'utf8'))
        .split('\n').slice(3, -2).join('\n').concat('\n')
        .replace(/{{(\w+)}}/g, (match, key) => tokens[key] ?? match) : null;
      const exists = await check(target, template ? 'file' : 'directory');
      if (exists && template && !prior?.complete && (await fs.readFile(target, 'utf8')) !== body) {
        throw Error('Existing file differs from partial run: ' + target);
      }
      outputs.push({ item, target, body, exists });
    }
    return outputs;
  }

  // 발급 이력은 프로젝트 폴더를 보존하여 유지한다. 보관 영역으로 이전된 ID도 검사한다.
  await checkIssuedId(projects, id, project);
  await checkIssuedId(path.join(vault, '90 - Archive'), id, project);
  const prior = await inspect();
  if (dryRun) {
    const outputs = await compare(prior);
    return { project, dryRun, existing: [...(prior ? [planned[0]] : []), ...outputs.filter(o => o.exists).map(o => o.item), ...(prior?.complete ? [planned.at(-1)] : [])],
      pending: [...(!prior ? [planned[0]] : []), ...outputs.filter(o => !o.exists).map(o => o.item), ...(!prior?.complete ? [planned.at(-1)] : [])] };
  }

  // 동일 ID의 생성과 복구를 한 번에 한 실행으로 제한한다.
  if (!prior) await fs.mkdir(project);
  const handle = await fs.open(lock, 'wx');
  try {
    const current = await inspect(!prior);
    const outputs = await compare(current);
    const journal = current ?? { input, created };
    if (!current) await fs.writeFile(manifest, JSON.stringify(journal, null, 2) + '\n', { flag: 'wx' });
    completed = [planned[0], ...outputs.filter(o => o.exists).map(o => o.item)];
    for (const output of outputs.filter(o => !o.exists)) {
      if (output.body === null) await fs.mkdir(output.target);
      else await fs.writeFile(output.target, output.body, { flag: 'wx' });
      completed.push(output.item);
    }
    // 완료 마커는 별도 배타 파일로 기록해 발급 정보를 덮어쓰지 않는다.
    const marker = path.join(project, '.project-created');
    if (!await check(marker, 'file')) await fs.writeFile(marker, '', { flag: 'wx' });
    completed.push(planned.at(-1));
    return { project, completed, pending: [] };
  } catch (error) {
    throw Error(JSON.stringify({ project, completed, pending: planned.filter(item => !completed.includes(item)), error: error.message }));
  } finally {
    await handle.close();
    await fs.unlink(lock);
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  const args = process.argv.slice(2);
  try {
    if (args.length < 4) throw Error('Usage: node Create-Project.mjs ID NAME TYPE ENV [MODULE...] [--dry-run]');
    const [id, name, type, environment, ...options] = args;
    const dryRun = options.includes('--dry-run');
    console.log(JSON.stringify(await createProject({
      id, name, type, environment, modules: options.filter(arg => arg !== '--dry-run'), dryRun
    }), null, 2));
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}
