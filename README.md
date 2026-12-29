# Handprint

**Exploring the impact of human action on the generative logic of spatial configurations.**

Handprint is a mobile app for spatial designers. It records motion data from a phone as someone moves through a space, and exports it as XYZ data that can be turned into a point cloud, a movement trajectory or a digital space.

![Point cloud of everyday movement around a desk](docs/images/point-cloud.png)

## About

📑 If our description of the 「being」 of the world originates from the perception of body and consciousness, then from a certain perspective, our understanding of the world as a whole is actually only the 「part」 that we can perceive 👁️ Based on this viewpoint, many scholars agree that human behavior emerged before architecture. For example, because humans need sacrifices, they build altars. Because humans need to cook, they build kitchens 🧑‍🍳 Because humans need to sleep, they build bedrooms... So can we assume that human behavior drives the design of architecture?

📲 To answer this question, I plan to develop an APP for spatial design practitioners to collect the shapes of the spatial areas that users have touched on a daily basis 💿️ The final collected sample data will be used to create a digital space for storing collective spatial cognitive awareness 🤳 In addition, this APP can also capture the user's movement trajectory and trend. We can convert the collected data into a digital point cloud collection (DPC) to provide designers with quantified user information for design reference ☁️ This interdisciplinary space computational interaction design project, which is related to architecture/interior/landscape, is also an important component of my [@edinburghuniversity](https://www.instagram.com/edinburghuniversity/) [@edinburghcollegeofart](https://www.instagram.com/edinburghcollegeofart/) Bachelor Dissertation 📃

🛜 In the future, I'll further optimize this APP and continue to open it as an open source project to all the public. Enable everyone to create their own digital world. At the same time, lowering the entry threshold for design allows everyone to become a designer.

| | |
|---|---|
| **Author** | Shenxu Zhu |
| **Project site** | 36 Chalmers St, Edinburgh, EH3 9FE, Scotland, UK 🏴󠁧󠁢󠁳󠁣󠁴󠁿 |
| **Project period** | January – February 2024 |
| **Code in this repository** | Version 1.0.0, August 2024 |
| **Context** | Student work from Shenxu Zhu's time as a Junior Research Assistant at the UK's CoSTAR Realtime Lab, which is led by Abertay University in partnership with the University of Edinburgh |

## How it works

![From phone data to spreadsheet, point cloud, trajectory and spatial range](docs/images/pipeline.png)

1. **Collect.** The app listens to the phone's accelerometer while recording.
2. **Export.** The samples are saved on the phone as a CSV file, or sent to the server, which returns a download link to an Excel file.
3. **Visualise.** A Grasshopper definition reads the table and generates a 3D point cloud: [Visualization Tool.gh](https://drive.google.com/file/d/1kYIAMeVfHVJGAfxoiEtVA90s2-1MHp2I/view?usp=sharing). Rename the file to the `sheet XXX` format and save it as CSV before importing it.
4. **Interpret.** The points can become a movement trajectory, or a volume showing the range of space an action needs. Several recordings can be combined into one collective digital space.

The cube is the project's spatial "meta-unit". People recognise space mainly through six directions: up, down, left, right, front and back.

![Five everyday activities shown as points, trajectories and spatial ranges](docs/images/software-tests.png)

## Using the app

<img src="docs/images/interface.png" alt="Handprint main screen" width="240">

| Button | What it does |
|---|---|
| **Instruction** | Opens the in-app guide |
| **Start Record / Stop Record** | Starts and stops recording, then previews the data |
| **Upload Data** | Stores the samples in the server's database |
| **Download Excel** | Saves `coordinates.csv` in the app's download folder on the phone |
| **Share Link** | Creates an Excel file on the server and copies its download link |

Keep the phone perpendicular to the ground while recording. The app does not read the gyroscope, so tilting or rotating the phone adds error.

## Repository layout

```
app/      Mobile app (uni-app, Vue 3)
server/   API for uploads and share links (Django)
docs/     Images from the project portfolio
```

## Running it

### Server

```bash
cd server
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:9527
```

This uses SQLite and debug mode, for local testing only. For MySQL or a public server, set the environment variables listed in [`server/.env.example`](server/.env.example).

| Endpoint | Method | Purpose |
|---|---|---|
| `/api/upload` | POST | Store `{"coordinates": [{"x", "y", "z"}, ...]}` |
| `/api/share` | POST | Create an Excel file and return its link |
| `/download/<id>/` | GET | Download that Excel file |
| `/api/register`, `/api/login` | POST | Early account endpoints, not used by the app |

### App

1. Set your server's address in [`app/config.js`](app/config.js).
2. Run `npm install` in `app/`.
3. Open `app/` in [HBuilderX](https://www.dcloud.io/hbuilderx.html) and run it on an Android phone. To build your own package, get your own uni-app AppID in `manifest.json`.

## Known limitations

- **Values are accelerometer readings, not distances.** This version saves each reading directly as X, Y and Z. The Kalman filter and the acceleration-to-displacement calculation described in the project portfolio are not in this source, because the code for that version has been lost.
- Every recording has some error, so the app suits small spaces better than large ones.
- The API has no access control, and the account endpoints store passwords as unsalted MD5. Replace them before using the server with real users.

## License and contact

This APP is open source. Welcome to use it for free, except for commercial activities. If there is a need, please feel free to contact me: ethanzhu428@gmail.com

The full terms are in [LICENSE](LICENSE) (PolyForm Noncommercial License 1.0.0).

Required Notice: Copyright 2024 Shenxu Zhu
