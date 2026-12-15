import type { On } from 'claude-code'

import { FILES } from './plugin-files'

/**
 * Serves the plugin's own files to the module, as installed. `changes` adds or replaces files by their path
 * in the plugin; a folder in `unreadable` cannot be listed or read.
 */
export function serveFiles(on: On, changes: Record<string, string> = {}, unreadable: readonly string[] = []): void {
  const files: Record<string, string> = { ...FILES, ...changes }
  const refuse = (path: string) => {
    if (unreadable.some(folder => path.includes(`/${folder}`))) throw new Error(`EACCES: ${path}`)
  }
  on('fs.list', (_, e) => {
    const path = String(e.path)
    refuse(path)
    const names = Object.keys(files)
      .filter(file => path.endsWith(`/${file.slice(0, file.lastIndexOf('/'))}`))
      .map(file => file.slice(file.lastIndexOf('/') + 1))
    return { value: names.map(name => ({ name, kind: 'file' as const, size: 1, mtimeMs: 0, isLink: false })) }
  })
  on('fs.read', (_, e) => {
    refuse(e.path)
    const file = Object.keys(files).find(known => e.path.endsWith(`/${known}`))
    if (file === undefined) throw new Error(`ENOENT: ${e.path}`)
    return { value: files[file] ?? '' }
  })
}
