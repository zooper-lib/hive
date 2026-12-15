export type HiveActivity = { skill: string; lead: string }
declare module 'claude-code' {
  interface PluginState {
    'hive-look': { activity: HiveActivity | null }
  }
}
