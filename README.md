# Pigeon Post

*Same-day delivery. Weather permitting.*

Say “Hey Siri, Send a Pigeon” to leave a note on your household’s TRMNL display. Each sender has a postal title. The latest five notes appear in order, with the newest at the bottom and older notes fading as new mail arrives.

| Mail delivered | Awaiting a delivery |
| :---: | :---: |
| <img src="previews/messages.png" width="400" alt="Five household notes about a cat getting a second lunch"> | <img src="previews/empty.png" width="400" alt="The afternoon pigeon carrying an envelope above the Siri prompt"> |

## Set up TRMNL

1. Create a private plugin named **Pigeon Post** in TRMNL. Choose **Webhook** and keep webhook data sharing off.
2. Paste [custom_fields.yml](custom_fields.yml) into **Custom Fields** and save. Register at least one pigeon using the fields below.
3. Copy [full.liquid](full.liquid) into the full-screen markup editor and save. Add the plugin to your display’s playlist. The layout targets 800 × 480 landscape with TRMNL Framework 3.4.
4. Follow the iPhone setup below or send a test note with [send.py](send.py). TRMNL stores the latest eight notes. No separate server is required.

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

1. In the plugin settings copy **Webhook URL**. Keep it private. Anyone with this URL can read or change the board. Use it only on trusted phones.
2. In Shortcuts tap **+** and name the shortcut **Send a Pigeon**.
3. Add **Ask for Input**. Choose **Text** and use “What shall the pigeon carry?” as the prompt. Rename the output variable **Note**.
4. Add **Format Date**, choose **Current Date** as its input, and set Date Format to **Custom**. Use `MMM d · h:mm a`. This uses the phone's local time. Include the date so the display stays accurate overnight.
5. Add **URL** and paste the private webhook URL. Add **Get Contents of URL** using that URL. Expand its options, choose **POST**, then **JSON** for Request Body. Build this tree with **Add new field**. The first three keys are siblings. Select the two variable tokens from Shortcuts.

```text
merge_strategy    Text          stream
stream_limit      Number        8
merge_variables   Dictionary
  messages        Array
    Item 1        Dictionary
      sender      Text          pigeon_1
      sent_at     Text          [Formatted Date]
      body        Text          [Note]
```

6. Add **Show Result** for the first test and select the response from Get Contents of URL. Send one short note from each phone, using a different sender ID on each. Confirm both notes remain in the second response or in the plugin preview. If only the latest survives, check the top-level stream fields. Remove Show Result after testing to keep the log private. For a spoken confirmation, add **Speak Text** with “Pigeon dispatched!” after checking for a successful response. Add the shortcut to the Home Screen with [the pigeon icon](pigeon-post.png).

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
