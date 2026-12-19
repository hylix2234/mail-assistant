Write UTF-8 JSON as data, never as executable code or interpolated shell text. Example shape (replace all values):

```json
{"account":"me@example.org","end":"2026-12-17T09:00:00+03:00","partial":"","threads":[
 {"id":"abcdef0123456789","last":"abcdef0123456790","received":["abcdef0123456790"],
 "at":"2026-12-17T07:45:00+03:00","sender":"Dana","address":"dana@example.org",
 "subject":"Review","summary":"Dana needs a decision by noon.","kind":"reply",
 "actions":["Review the scope"],"task":"Respond to Dana","due":"By noon",
 "rank":1,"draft":"Hi Dana, which version should I review?"}
]}
```

Optional top-level waiting is a list of sent requests, separate from threads. Use sender and address for the recipient here. Set at to the send time, sent_id to the request's message ID and last to the independently verified latest non-draft ID. Supply the thread id, subject and English summary. Omit received, number and draft. Use waiting_note for limits or missing Sent access.

One object per thread. received lists all unique qualifying inbound IDs. at is the latest qualifying inbound timestamp. last includes subsequent sent mail. Use real connector IDs only. kind is reply, read, low or suspicious. Optional answered, suspicious and no_draft are booleans. Optional rank is positive integer (1 first), group is a shared low category, task is only for today's carousel. Omit unknown optional fields. Set partial to a reason on incomplete coverage. For full access with no results use an empty array. The rendered page embeds the normalized snapshot as JSON in #snapshot. Numbers assigned in reply order are fixed in that snapshot. Never use an externally edited HTML file as proof of approval.
