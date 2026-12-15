/** The Hive activity invoked last in the main session; `lead` is empty for an activity nobody leads. */
export type Activity = { skill: string; lead: string }

/** The name of the persona each identified subagent works as, by the subagent's id. */
export type Reviewers = Readonly<Record<string, string>>

declare module 'claude-code' {
  interface PluginState {
    hive: { activity: Activity | null; reviewers: Reviewers }
  }
}
