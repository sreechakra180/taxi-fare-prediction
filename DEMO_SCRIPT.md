# Demo script: Taxi Fare Prediction

Video: [DEMO_VIDEO.mp4](./DEMO_VIDEO.mp4) (45 s, Real Output)

| Time | On screen | Narration |
|---|---|---|
| 0:00-0:08 | Title card | How much will a taxi trip cost? This course project learns the answer from ten thousand past trips. |
| 0:08-0:18 | Architecture diagram | The script turns dates into hour, weekday and trip minutes. Then it compares models on trips they have not seen. |
| 0:18-0:30 | Compare three models | Always guessing the average is wrong by more than sixteen dollars. A simple linear model is wrong by about four, and gradient boosting by about three. |
| 0:30-0:38 | The features | One step is simple: the time between pickup and drop off becomes the trip length in minutes. |
| 0:38-0:45 | How to run and status | The two notebooks go further, with charts, more models and tuning. |

<!-- detailed-video:start -->
## Detailed video

Video: [DEMO_VIDEO_DETAILED.mp4](./DEMO_VIDEO_DETAILED.mp4) (3:07, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Wrong by 16 dollars, then by 3 | How much does a trained model really help? To know that, you first need a very simple guess to beat. |
| 0:06 | What will the taxi cost? | The price of a taxi depends on the distance, the time, the place, and the extras. |
| 0:12 | What will the taxi cost? | This course competition asks for a model that learns the price from past trips. |
| 0:17 | What it can do | These are the main features. 10,000 past trips. Two full notebooks. |
| 0:24 | What it can do | Also: short baseline script. Five-fold cross-validation. |
| 0:29 | Architecture | The trips are read, and turned into features. |
| 0:33 | Architecture | Several models learn from them, and one gives the price. |
| 0:37 | One run, step by step | Here is one run, step by step. Load the trips. Build time features. |
| 0:44 | One run, step by step | Then: fill missing values. Compare models with cross-validation. |
| 0:50 | How the code is organised | The code has 3 main parts: notebook, kaggle notebook and baseline. |
| 0:55 | How the code is organised | The best place to start reading is the first one. Its job: full analysis. |
| 1:01 | Making features | A date is hard for a model. So it becomes the hour, and the day of the week. |
| 1:07 | Making features | The time between pickup and drop off becomes the length of the trip in minutes. |
| 1:12 | No cheating | Missing values are filled inside the pipeline. So the test part never influences the training. |
| 1:18 | No cheating | An unknown category is ignored, and does not cause an error. |
| 1:23 | Three models | I compare three models, each with five rounds of testing. The first one always says the average. |
| 1:30 | Three models | It is wrong by more than sixteen dollars. A linear model is wrong by about four. |
| 1:36 | Three models | Gradient boosting is wrong by about three. That is the one to improve. |
| 1:41 | Fair testing | Every trip is used for testing exactly once. The mean error is in dollars, so everybody understands it. |
| 1:49 | How to read the result | The mean error tells you the typical mistake in dollars. A few very long trips can still be far off. |
| 1:55 | How to read the result | Gradient boosting wins, because the price does not grow in a straight line. There are fixed fees, and airport rates. |
| 2:04 | Design choices | Why is it built this way? Always compare with a simple guess first. |
| 2:09 | Design choices | Another choice: cross-validation gives a fair score. |
| 2:13 | Size and tools | It is built with Python, pandas, scikit-learn and XGBoost. |
| 2:18 | Size and tools | In total, it has about 1,788 lines of code in 7 files. There are no automated tests yet. |
| 2:27 | What a reviewer should know | The course notebooks have no saved results. Run them once, and save them with the output. |
| 2:33 | What a reviewer should know | Ask which features are known before the trip. The length in minutes is known only at the end. |
| 2:39 | What a reviewer should know | The settings of the model are the standard ones. Tuning would help a little. |
| 2:44 | What a reviewer should know | There are no automated tests. A test for the date step would catch most mistakes. |
| 2:50 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 2:56 | Run it yourself | Its status today: completed, baseline live tested. |
| 3:01 | Closing card | Always start with a simple guess. Then you know what the model is worth. |

<!-- detailed-video:end -->
