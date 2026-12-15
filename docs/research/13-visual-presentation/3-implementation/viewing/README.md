**Concluded on 2026-12-15.** Nothing here is left to do. Kept as a record of the last look.

# What is left to look at

Setup as before (`CLAUDE_CODE_PLUGIN_DIRS` pointing to `viewing/plugin`, folder `viewing/project`). Start a new session in each app. Everything else has passed and is not looked at again. The earlier samples are in `earlier-samples/`.

## 1. Links across parts (both apps)

Type exactly this. The file is `check.md`, not `sample.md`:

    Read check.md. Then answer with its content, word for word, as your own reply, with nothing before or after it.

The reply starts with "Two of my colleagues looked at it."

- Cora's contribution holds the link "the guide". A click opens https://example.com/guide
- Diego's contribution (number 2 in the list) holds the link "the table". A click opens https://example.com/table

Passed when both are links and open these addresses. `[the guide][1]` with brackets means failed.

## 2. Reviewer, Claude Desktop

1. Close every side pane, above all the Background tasks pane, and make the window wide.
2. Find the session rail: the column to the right of the conversation, with cards such as Environment and Context. If it is not there, press Cmd+Shift+A, or use the button at the top right of the conversation ("Show session rail"; some installations call it "Activity panel").
3. Type:

       Read tilda.md. Then start one general-purpose subagent in the background. Its prompt is the complete text of that file, word for word, followed by: Run the command sleep 120, then answer done.

4. While it runs, scroll the rail to its end. The last card is "Background tasks", with "1 running". Its row should show a coloured bar and "Tilda" before the description.
5. Click the row: the agent opens. Close that pane again; it can take the rail's place.
6. Right-click the row and choose Stop. The row goes.

If the card is there and its row has no bar and no name, that is a finding: a screenshot of the whole window helps.

## 3. Reviewer, VS Code

1. `/focus on`, then the same prompt as in 2.
2. While Tilda's row is shown, open the Agent map, choose the agent and press "Stop agent".
3. Passed when the agent stops and Tilda's row goes from the conversation.

The row itself has nothing to click in VS Code, also without Hive. `/focus off` brings the ordinary view back.
