# NYE 2027 dashboard

Three web pages for the New Year 2027 countdown event support. They are made for a big screen (16:9), have their own layout for phones held upright, and are ready to host as they are.

| Page | What it is |
| --- | --- |
| `launch.html` | Kickoff page: a guest presses the button, then loading, countdown and title page, and it opens onto the dashboard |
| `launch-loop.html` | The launch page as a loop: it starts by itself, never opens the dashboard and begins again after the title page. Browsers keep it silent until one click or key press on the page. Made from the same source as `launch.html` |
| `index.html` | The dashboard (version 90) |
| `celebrate.html` | The midnight celebration. The dashboard starts it at 11:59:50 PM on December 31, Philippine time. A crowd shouts the last ten numbers and the music starts at midnight. The Sound button in the dashboard's menu silences it. To rehearse it, set `TRY` to `True` in `source/dashboard/mklast.py`, which adds "Try last minute" to the menu; keep it off on the live site |

**Keep the three files in the same folder with these names.** They open each other by name.

## Hosting

Any static web host works. Open `launch.html` for the kickoff, or `index.html` for the dashboard alone.
Open dashboard screens check their own address once a minute and reload when a new `index.html` is published. They wait while someone is typing and around midnight. `launch.html` needs a manual reload.

## Results and settings

The dashboard reads the field test results and the live chat from two Google Sheets, each shared as "Anyone with the link: Viewer". The 4G and 5G traffic and user charts show sample numbers until their data source is connected (`series` and `TF_SAMPLE` in `source/dashboard/mktraffic.py`). `PAGE_URL` is still empty:

| Setting | File | For |
| --- | --- | --- |
| `SHEET` | `source/dashboard/mksheet.py` | The field test results sheet |
| `CHAT_SHEET` | `source/dashboard/mkchatsheet.py` | The sheet behind the shared live chat |
| `CHAT_FROM` | `source/dashboard/mkchatsheet.py` | Chat messages before this day are left out |
| `SAMPLE_UNTIL` | `source/dashboard/mkdemo.py` | Sample mode for demonstrations: until this time every screen shows made-up test results marked "Sample data". Results sent from `REAL_FROM` on take the place of the samples, one operator and place at a time. After it, the results sheet is shown. "Sample data" in the menu switches one screen |
| `AR`, `PICK`, `averages` | `source/dashboard/mkpick.py`, `mkavg.py` | Areas and Test points in the menu, both with more than one choice. Areas alone are cycled point by point. Two or more test points become one average per area, of the latest day with results or the dates chosen in the filter |
| `FIRST` | `source/dashboard/mkfront.py` | The operator in the middle when the launch page opens onto the dashboard: Globe |
| `CHIME`, `CALLS` | `source/dashboard/mkchime.py` | The chimes of the last minute: a rising run at 11:59:00 PM, then five, four, three and two strikes every 10 seconds, and one deep strike at 11:59:50. `bells` or `tones` |
| `LOOK` | `source/dashboard/mkregion.py` | How long the map shows a whole area with its event regions when it moves to another area, in milliseconds (0 = no stop). The regions are in `regions.json` |
| `TRAFFIC_SHEET`, `TF_START` | `source/dashboard/mktsheet.py` | Where the 4 charts get the area totals: the "Totals" tab of a shared sheet; until that has been read, the file `totals.csv` (area totals only: no region rows, no site or cell names). Zeros and incomplete steps are left out (`PARTIAL`). `TF_START` is when the event data begins (December 31, 9 AM): once the sheet has data from then on, all earlier data is ignored and "Trial data" disappears by itself |
| `DROP`, `HISTORY`, `THEMES` | `source/dashboard/mkinsight.py` | The ticker's insights from the totals sheet: users and traffic of each area, peaks and new highs (during the event since `TF_START`, also past midnight), and the busiest site (tab "Top"). Zeros and sudden drops are never told |
| `sites.json` | `source/dashboard/mksites.py` | The event sites that pop up on the map at a test point (COW, scaffold, macro and so on). Positions are in metres and approximate, by type only: no site names |
| `BANNER` | `source/dashboard/mkvideo.py` | The motion graphics banner that the video panel plays while `VIDEO_LINK` is empty and no camera is chosen: `banner.mp4`, beside `index.html` |
| `VIDEO_LINK` | `source/dashboard/mkvideo.py` | A public video link that every visitor sees in the video panel. Empty: the panel only shows what is chosen in the menu of that computer (Live video for a camera or a virtual camera, Video link for a pasted link). For a Facebook live use the address with `/videos/` in it; the video must be public |
| `FIRST_WAIT` | `source/dashboard/mkfirst.py` | From midnight to the end of January 1 (Philippine time), whoever opens the dashboard sees the celebration first, once per tab, with a Skip button. Not on screens that refresh themselves, and not when the launch page opens the dashboard. If the celebration has not loaded after this many milliseconds, the dashboard shows. "Celebration page" in the menu plays it at any time |
| `UNIT` | `source/dashboard/mkaxis.py` | The words under the chart names (what the side axis counts). The step also draws the axes and puts 4G above 5G |
| `HIDE0`, `SHOW0`, `HIDEV` | `source/dashboard/mkparts.py` | `HIDE0`: panels that start hidden (now none). `SHOW0`: panels that come back once even where they were saved as hidden (now the charts). Raise `HIDEV` when either changes |
| `PARTS` | `source/dashboard/mkparts.py` | The panels that can be hidden, each with its own button (it shows while the mouse moves or after a touch). The menu lists the hidden ones. The choice is kept on each device, and the other panels take the free space |
| `PAGE_URL` | `source/dashboard/mkqr.py` | Address in the QR code. Empty means the address the page is hosted at |

Everyone who can open the page can also find these addresses. Never put a password or private key in them.

## Phone layout

`PHONE_VIEW` turns the layout for upright phones and tablets on or off. It is in `source/dashboard/mkmobile.py`, `source/launch/launch.src.html` and `source/midnight/show.src.html`. Held sideways, a phone shows the big screen layout; all three pages then fill the phone's whole screen (`source/dashboard/mkwide.py`, `source/shared/turn.js` for the launch page and the celebration).

## Changing the pages

Edit the files in `source/`, not the finished pages, then rebuild. This needs Python 3, Node.js and Bash (Git Bash or WSL on Windows).

```
cd source
npm install
pip install -r requirements.txt
bash build.sh 98
```

The number is the dashboard's new version number. The new pages go to `source/out/`. Check them there, then copy them over the three pages in the top folder and commit.

| Folder | Contents |
| --- | --- |
| `source/dashboard` | `lay.html` is the base; `build.sh` shows the order in which the `mk*.py` steps add to it |
| `source/launch` | `launch.src.html` (words and times are in SETTINGS), the Opti film, the photos, and the close-ups of the deployed solutions in `solutions` (SOLUTIONS in SETTINGS turns that step off), and the music and sound effects in `sound` (original, made by `music.py`, which holds the step times too; loudness is MUSIC in SETTINGS) |
| `source/midnight` | `show.src.html` (words, wishes and times are in SETTINGS), and the crowd and music in `sound` (loudness is MUSIC in SETTINGS). `music.py` makes the music: original except for the traditional Auld Lang Syne, played with the MuseScore_General sound font (MIT licence). `crowd.py` makes the crowd from computer voices (Kokoro-82M, Apache 2.0) |
| `source/shared` | Partner logos and the font |

`ov.py`, `prep.py`, `prepw.py`, `city.mjs`, `flat.mjs`, `holo.py`, `terr.py`, `ovd.py`, `ovp.py`, `ovw.py` and `t.js` made the map pictures and shapes. They are kept for reference, are not part of `build.sh`, and need extra tools and downloaded map data.

## Credits

- Maps: Overture Maps Foundation and OpenStreetMap contributors. Keep the credit line on the map.
- Goat in the midnight celebration: adapted from Skoll, [game-icons.net](https://game-icons.net), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Keep the credit shown on the screen.
- Code: GridStack, three.js and a QR code generator.
- Fonts: Red Hat Display, Sofia Sans, Noto Emoji, Noto Serif TC.
- Logos and event photos belong to their owners and are not covered by any license in this repository.
