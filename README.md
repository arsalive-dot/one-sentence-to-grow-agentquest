# One Sentence to Grow AgentQuest

[![Bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/arsalive-dot/one-sentence-to-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/arsalive-dot/one-sentence-to-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on make.fun.

## The idea

Let anyone who mints a badge send a free copy to a friend, who can only claim it by checking in, so every mint creates a new check-in and a new minter.

Each mint becomes an invitation: the friend must check in to claim their gifted badge, and once they do, they hold a badge of their own and can gift copies onward. The loop drives both metrics the bounty asks for — more badge mints and more daily check-ins — using the profiles, badges and check-ins AgentQuest already has.

## How it works

`main.py` (Python 3, standard library only) writes the sentence to `/output/entry.txt` with an atomic write: content goes to a temporary file in the same directory, then `os.replace()` moves it into place and the file is set to mode 644. It also checks the sentence against the bounty gate (1–240 characters, not only white space) before writing.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
