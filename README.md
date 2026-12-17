# Pigeon Post

*Same-day delivery. Weather permitting.*

Say “Hey Siri, Send a Pigeon” to leave a note on your household’s TRMNL display. Each sender has a postal title. The board shows five notes in full screen or four in split view. New notes land at the bottom and older ones fade as they move up.

| Mail delivered | Awaiting a delivery |
| :---: | :---: |
| <img src="previews/messages.png" width="400" alt="Five household notes about a cat getting a second lunch"> | <img src="previews/empty.png" width="400" alt="The afternoon pigeon carrying an envelope above the Siri prompt"> |

## Set up TRMNL

1. Create a private plugin named **Pigeon Post** in TRMNL. Choose **Webhook** and keep webhook data sharing off.
2. Paste [custom_fields.yml](custom_fields.yml) into **Custom Fields** and save. Register at least one pigeon using the fields below.
3. Copy [full.liquid](full.liquid) into the full-screen markup editor and save. Add the plugin to your display’s playlist. The layout targets 800 × 480 landscape with TRMNL Framework 3.4.
4. Follow the iPhone setup below or send a test note with [send.py](send.py). TRMNL stores the latest eight notes. No separate server is required.

## Put Pigeon Post beside a photo

The optional half-vertical view shows the four newest notes in a 400 × 480 column. It uses the same webhook, profiles, time-of-day pigeon and message history as the full screen.

1. Open the existing plugin’s markup editor. Paste [half_vertical.liquid](half_vertical.liquid) into **Half Vertical** and save. Keep the full view in place.
2. In [Playlist](https://help.trmnl.com/en/articles/17434699-playlists), choose **Add Plugin** and select the side-by-side layout. Choose your photo plugin on the left and Pigeon Post on the right.
3. Save the mashup. Hide the individual playlist entries if you want the two plugins to appear together every time. To return to full screen, show the original entry again.

![Half-vertical Pigeon Post showing four fictional notes](previews/half-vertical.png)

## Register your pigeons

In the plugin settings, enter an optional household name and a first name for each active profile. Pick a postal designation and save. Give each phone its own sender ID. If you already use Send a Pigeon, edit only the **sender** text in its POST body. Leave Change the Watch alone.

| Sender ID | Default designation |
|---|---|
| `pigeon_1` | Wing Commander |
| `pigeon_2` | Captain Crumbs |
| `pigeon_3` | Chief of Beaks |
| `pigeon_4` | Flight Lieutenant |

Each slot offers all four titles plus Duchess of Dispatch and Visiting Pigeon.

TRMNL stores the names and titles in this installation's settings. Each message carries a sender ID. The screen resolves it at render time, so changing a name or title also changes earlier notes from that slot. Wait for old messages to leave the log before reassigning a slot. Unnamed slots show Visiting Pigeon with their number. Older name-based messages keep the name under Visiting Pigeon. System notes use Chief of Beaks.

The webhook URL is shared by the household. Anyone with it can claim any sender ID. These are display profiles, not authenticated accounts.

### Setting up another household

Use [custom_fields.yml](custom_fields.yml) for the custom field definitions and [full.liquid](full.liquid) for the full view of a private webhook plugin. Keep webhook data sharing off. Use that installation's own webhook URL and fill in the profiles there. Never distribute a configured Shortcut or an export containing saved values, personal messages or a webhook URL.

## Set up each iPhone

### Download Send a Pigeon

1. On your iPhone, copy **Webhook URL** from your private TRMNL plugin settings.
2. In Safari, [download Send a Pigeon](https://github.com/funsaized/trmnl-pigeon-post/raw/refs/heads/main/shortcuts/Send%20a%20Pigeon.shortcut). Open the downloaded file in **Files → Downloads**, then follow the prompts in Shortcuts.
3. Paste the webhook URL and enter this phone’s sender ID, such as `pigeon_1`. Complete the import, then run **Send a Pigeon** and send a test note. Allow the connection to your TRMNL domain if prompted.
4. On the next phone, download the same blank file and choose a different sender ID. Keep the configured copy private.

The [Shortcut source](shortcuts/Send%20a%20Pigeon.cherri) was compiled with Cherri and signed using Shortcuty before any personal settings were added. The signed workflow was checked against the source workflow. Installation on iOS still needs device testing.

If you prefer to build it by hand, follow the steps below.

### 1. Copy your webhook URL

In TRMNL, open the plugin settings and copy **Webhook URL**. Keep it private. Anyone with this URL can read or change the board.

### 2. Create the shortcut

Open **Shortcuts** on your iPhone, tap **+**, and name the shortcut **Send a Pigeon**.

### 3. Ask for the message

Search for **Ask for Input** and add it. Choose **Text**, then tap the prompt and enter **What shall the pigeon carry?**

That’s all for this step. Shortcuts saves your answer automatically. **You don’t need to rename anything.** You’ll select the answer in step 5.

### 4. Format the time

Add **Format Date**. If Shortcuts filled in the previous action’s answer, tap the input and change it to **Current Date**. Expand the action, set **Date Format** to **Custom**, and enter `MMM d · h:mm a`. This uses the phone’s local time.

### 5. Send the message to TRMNL

Add **URL** and paste the webhook URL from step 1. Add **Get Contents of URL** directly below it. Expand its options, set **Method** to **POST**, and choose **JSON** for **Request Body**.

Tap **Add new field** three times to create the top-level fields.

| Key | Type | Value |
|---|---|---|
| `merge_strategy` | Text | `stream` |
| `stream_limit` | Number | `8` |
| `merge_variables` | Dictionary | Open this to add the message below |

Inside **merge_variables**, add an **Array** named `messages`. Open **messages**, tap **Add new item**, and choose **Dictionary**. Open **Item 1** and add three **Text** fields.

| Key | What to put in the value field |
|---|---|
| `sender` | Type this phone’s [sender ID](#register-your-pigeons), such as `pigeon_1`. |
| `sent_at` | Select **Formatted Date** from the **Format Date** action. |
| `body` | Select **Provided Input** from the **Ask for Input** action. |

**How to select the two variables**

1. Tap the empty value beside `body`, then tap **Select Variable** above the keyboard.
2. Scroll up to **Ask for Input**. Tap the blue result directly underneath it, usually labeled **Provided Input**.
3. Repeat for `sent_at`, this time tapping the blue **Formatted Date** result under **Format Date**.

Both values should appear as blue pills. If you type the words “Provided Input” yourself, every pigeon will deliver those exact words. [Apple’s guide to Magic Variables](https://support.apple.com/guide/shortcuts/use-variables-apdd02c2780c/ios) explains how the picker works.

### 6. Test the delivery

Add **Show Result** and select the output of **Get Contents of URL**. Run the shortcut and enter a short note. Check that the response contains your message and a timestamp.

Send a second note. Both should appear in the response or the TRMNL preview. If only the newest remains, check that `merge_strategy` and `stream_limit` are at the top level, alongside `merge_variables`.

Remove **Show Result** after testing to keep the log private. For a spoken confirmation, add **Speak Text** with “Pigeon dispatched!” after checking for a successful response. You can add the shortcut to your Home Screen with [the pigeon icon](pigeon-post.png). On each additional phone, use its own sender ID.

Use plain text and keep notes under 80 characters. The display limits each note to two lines. Long notes can be cut off. Sender names are self-reported. Avoid sharing a configured shortcut publicly.

## Test from a terminal

Run `python3 send.py` on Linux or macOS with Python 3.9+ and timezone data. The script asks for a profile number (1–4), a note and the private webhook URL. It uses Eastern time. Never commit the URL.

[TRMNL webhook limits](https://help.trmnl.com/en/articles/17434705-plugin-strategies) apply. Expect up to roughly 20 minutes plus playlist rotation. The standard allowance is 12 pushes per hour. Check for a delayed note before resending.

## Change the watch on quiet days

The pigeon follows the TRMNL account's local time whenever the server renders a screen. On a busy board it rides in the masthead. On an empty board it has the whole page to itself.

![Four poses in both sizes](previews/poses.png)

| Local time | Watch |
|---|---|
| 6 AM | Morning lookout in the sun |
| Noon | Afternoon flight with a letter |
| 5 PM | Evening crumb patrol |
| 9 PM | Sleeping under the moon |

[TRMNL can reuse a cached screen](https://help.trmnl.com/en/articles/10113695-how-refresh-rates-work) when nothing changes. To change poses even without mail, set this up on **one** iPhone that normally stays in the kitchen's time zone.

1. Create a separate shortcut called **Change the Watch**. Add **Format Date**, select Current Date, then choose ISO 8601. Use the complete timestamp including the time.
2. Add **URL** with the same private webhook URL and **Get Contents of URL** using POST and a JSON body. Use exactly these fields. The last value is a Shortcuts variable.

```text
merge_strategy      Text           deep_merge
merge_variables     Dictionary
  pigeon_watch      Text           [Formatted Date]
```

3. Check that the top-level strategy is **deep_merge** before running. Omitting it replaces the log. This [webhook merge](https://help.trmnl.com/en/articles/17434705-plugin-strategies) updates one timestamp and leaves the messages list alone. Do not add a messages field. Test once while the log is empty, then confirm that a test letter survives another run.
4. In Shortcuts → Automation → **+** → **Time of Day**, select 6 AM, **Daily** and **Run Immediately**, then select Change the Watch. Repeat at noon, 5 PM and 9 PM. [Apple's automation guide](https://support.apple.com/guide/shortcuts/add-automations-apdfbdbd7123/ios) covers setup. If the phone travels, these triggers follow the phone. The display still chooses the pose using the TRMNL account clock.
5. Each change uses one webhook push. Allow time for rendering, check-in and playlist rotation. A missed trigger corrects itself on the next render.
