# Sizing

Each widget scales to fit its box. These heights match the widget's own shape, so nothing is wasted. They are worked out from the design size, not measured inside Notion yet.

| Widget | Design size | Height ÷ width | Column 700 wide | 800 wide | 900 wide |
|---|---|---|---|---|---|
| Calendar, Campus map | 880 x 600 | 0.68 | 477 | 545 | 614 |
| Countdown, Clock, Weather, Break roulette | 440 x 290 | 0.66 | 461 | 527 | 593 |
| Units | 880 x 440 | 0.50 | 350 | 400 | 450 |
| Semester, Music | 880 x 290 | 0.33 | 231 | 264 | 297 |
| Links | 480 x 600 | 1.25 | 875 | 1000 | 1125 |
| Headers: Courses, Schedule, To-do | 1400 x 240 | 0.17 | 120 | 137 | 154 |
| Headers: Database, Reminders, Goals | 760 x 240 | 0.32 | 221 | 253 | 284 |

- Links belongs in a narrow column. At 300 wide it wants 375 high, at 350 wide 438.
- Countdown, clock and weather are better in half-width columns: at 400 wide they want 264 high.
- If the box is a different shape, the background fills the extra space and the content stays centred.
- Below about 400 wide, settings on the strip widgets get cramped. The widgets themselves still read at 300.
- Settings on the long headers need about 85 high. Under 125 high the word SETTINGS is dropped to make room.
