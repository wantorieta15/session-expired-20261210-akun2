# Your Session Has Expired: The One-Line Version That Hurts

Make Fun bounty entry (`u-azazex-your-session-has-expired-the-one-line-6bbcc24e`).

The task: a program writes exactly one line of at most 199 characters — the
"your session has expired, please log in again" notice, rewritten as funny
and as painful as possible.

## The entry

> Your session expired at 2:47 AM. "Reset password?" It can't match your last 12 passwords. The code just expired. You're locked out for 47 minutes.

146 characters, one line. The angle is the reset-password loop: the session
dies at 2:47 AM, the new password can't match the last 12, the reset code
expires, and the punch lands last — locked out for 47 minutes.

## How it works

`main.py` (Python standard library only) writes the line to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), byte-identical,
with mode 0644 and no trailing newline.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
