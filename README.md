# notion
Sakura Electric Notion widgets.

- `index.html` is the built page. Embed one widget with `?w=<name>`.
- `src/gen.py` builds it. Calendar and shared code are in there; every other widget has its own file in `src/w/`.
- `tools/` holds the checking scripts. `docs/style-brief.md` is the design record.
- `SIZING.md` has embed heights.

## Build
```
cd src
npm install        # fonts, once
python gen.py      # writes ../index.html and live_test.html
```

## Check (needs `pip install playwright pillow` and `playwright install chromium`)
Run from `src`.
| Command | What it does |
|---|---|
| `python ../tools/err_check.py` | loads everything, prints nothing when clean |
| `python ../tools/behave.py` | clicks through the widgets, prints PASS or FAIL |
| `python ../tools/stress.py` | rough handling: fast clicks, odd input, midnight, no network |
| `python ../tools/audit.py` | text and button sizes at Notion size |
| `python ../tools/react.py` | lists pieces that ignore the mouse |
| `python ../tools/shots.py quote themes out.png` | picture sheet: `themes`, `states`, `sizes`, `frames` |
| `python ../tools/fps.py` | frames per second |
| `python ../tools/cal_check.py <folder>` | compares the calendar with saved pictures |

Base link: https://alexho76.github.io/notion/

## Widgets (`?w=`)
| Name | What it is | Link |
|---|---|---|
| calendar | Calendar with Daily Log | `?w=calendar` |
| tasks | Tasks | `?w=tasks` |
| courses | Courses | `?w=courses` |
| stats | Stats | `?w=stats` |
| links | Links (the old name `?w=menu` still works) | `?w=links` |
| clock | Clock | `?w=clock` |
| countdown | Countdown | `?w=countdown` |
| weather | Weather | `?w=weather` |
| focus | Focus timer | `?w=focus` |
| semester | Semester | `?w=semester` |
| month | Old calendar (replaced by calendar) | `?w=month` |

## Headers (`?w=header&h=`)
| Name | Link |
|---|---|
| todo | `?w=header&h=todo` |
| courses (not used: Units has its own title) | `?w=header&h=courses` |
| schedule | `?w=header&h=schedule` |
| database | `?w=header&h=database` |
| reminders | `?w=header&h=reminders` |
| goals | `?w=header&h=goals` |

Clock faces: add `&face=` moment, cafe, station, shibuya, city, orbit or blade. Colours: `&theme=` sakura, purple, red, vapor or mint, and `&mode=` day or night.

Open the base link with nothing after it to see the gallery.

## Preview other times of day
Open the page without `?w=`, choose Page preview, and use the two rows of arrows under the clock: the first flips through the clocks, the second through eight times of day. NOW goes back to the real time. It is only for looking: embedded widgets always show the real time.
