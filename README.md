# 🎯 Dots and Boxes AI Game | توثيق مشروع الذكاء الاصطناعي (Adversarial Search)

[![Algorithm](https://img.shields.io/badge/AI%20Algorithm-Depth--Limited%20Minimax%20%2B%20Alpha--Beta-8c1c32)](#)
[![Optimization](https://img.shields.io/badge/Move%20Ordering-17.3x%20Faster%20Pruning-b8934f)](#)
[![Interfaces](https://img.shields.io/badge/Dual%20UI-Tkinter%20GUI%20%26%20Unicode%20CLI-0f766e)](#)
[![Architecture](https://img.shields.io/badge/Architecture-Clean%20Game%20Contract%20%7C%20Immutable%20State-1d4ed8)](#)
[![Python](https://img.shields.io/badge/Python-3.x%20(Zero%20External%20Dependencies)-3776AB?logo=python&logoColor=white)](#)
[![Course](https://img.shields.io/badge/Course-Artificial%20Intelligence%20(BFCAI)-orange)](#)

> **AR:** مشروع **Dots and Boxes AI** هو نظام ذكاء اصطناعي متكامل يحاكي اللعبة الاستراتيجية الشهيرة **(النقاط والصناديق)** على رقعة بحجم $3 \times 3$ صناديق ($4 \times 4$ نقاط و $24$ ضلعاً)، مبني على خوارزميات **البحث التنافسي (`Adversarial Search`)**. يعتمد الوكيل الذكي (`AI Agent`) على خوارزمية **`Depth-Limited Minimax`** المدعومة بتقنية **التقليم ألفا-بيتا (`Alpha-Beta Pruning`)** وترتيب الحركات الواعدة (**`Move Ordering`**) لتسريع اتخاذ القرار بأكثر من **$17.3\times$** مع الحفاظ على نفس القرار الأمثل، بالإضافة إلى **دالة تقييم استدلالية (`Heuristic Evaluation Function`)** تقيس فارق الصناديق المكتسبة والصناديق القابلة للإغلاق الفوري (`Capturable 3-Sided Boxes`). صُمم المشروع وفق معمارية نظيفة (`Clean Modular Architecture`) تفصل تماماً بين منطق اللعبة ومحرك الذكاء الاصطناعي عبر واجهة مجردة (`Abstract Game Interface`) وحالة غير قابلة للتعديل (`Immutable State`)، ويدعم $3$ أنماط لعب (`Human vs Human`، `Human vs AI`، و `AI vs AI`)، و $3$ مستويات صعوبة (`Easy`, `Medium`, `Hard`)، مع واجهتين للتفاعل: **واجهة رسومية احترافية (`Tkinter GUI`)** بتصميم مستوحى من ألعاب الموبايل، و**واجهة طرفية نصية (`Terminal CLI`)**.  
> **EN:** **Dots and Boxes AI** is a complete **Adversarial Search** game-playing system on a $3 \times 3$ boxes grid ($24$ edges) powered by **Depth-Limited Minimax**, **Alpha-Beta Pruning**, **Move Ordering** ($17.3\times$ speedup), and a domain-aware **Heuristic Evaluation Function**. Built around a strict **Abstract `Game` Contract** and **Immutable `State`**, it supports three game modes (`Human vs Human`, `Human vs AI`, `AI vs AI`), three calibrated difficulty tiers (`Easy`, `Medium`, `Hard`), and dual interchangeable frontends (**Mobile-Styled `Tkinter` GUI** & **Interactive Unicode `CLI`**) using pure Python with zero external dependencies.

🎓 **Academic Supervision (الإشراف الأكاديمي):**
- **Course Instructor (الدكتورة الخاصة بالمادة):** **Dr. Esraa Abdelhamid (د. إسراء عبد الحميد)**
- **Teaching Assistant (المعيدة الخاصة بمادة الـ AI):** **Eng. Menna Youssif (م. منة يوسف)**
- **Institution (الكلية):** كلية الحاسبات والذكاء الاصطناعي — جامعة بنها (`Faculty of Computers and Artificial Intelligence — Benha University, BFCAI`) • *الفرقة الثالثة — قسم الذكاء الاصطناعي (`Third Year • Artificial Intelligence Department`)*

📌 **Current Deliverable Milestone (مخرجات المشروع المكتملة — Team #3):**
- ✅ **بيئة وقواعد اللعبة (`Game Engine`):** بناء الواجهة المجردة `Game`، تمثيل الحالة غير القابلة للتعديل `Immutable State`، وتطبيق قواعد `DotsAndBoxes` كاملةً شاملةً قاعدة الدور الإضافي (`Bonus Turn`) وإغلاق صندوقين بحركة واحدة (`Double-Box Capture`).
- ✅ **محرك الذكاء الاصطناعي (`Adversarial AI Engine`):** تطبيق `Depth-Limited Minimax` مع `Alpha-Beta Pruning` و `Move Ordering` ودالة التقييم `Heuristic Evaluation` وثلاثة مستويات صعوبة (`Easy`, `Medium`, `Hard`).
- ✅ **واجهات المستخدم وأنماط اللعب (`Dual UI & Game Loop`):** واجهة رسومية تفاعلية `Tkinter GUI` بثيم (`Burgundy & Beige`) مع مؤثرات بصرية (`Hover Preview` & `Pop Animation`)، بجانب واجهة `CLI` نصية مع التحقق الكامل من المدخلات (`Input Validation`).
- ✅ **الاختبارات وقياس الأداء (`Verification & Benchmarking`):** حزمة اختبارات آلية للقواعد (`200` مباراة عشوائية كاملة + `10` اختبارات وحدات)، وإثبات صحة التقليم عبر لعبة `NimGame`، وأداة قياس سرعة وقوة المستويات (`benchmark.py`).

🔗 **Quick Project Links (روابط المشروع السريعة):**
- 💻 **GitHub Repository (مستودع المشروع الرسمي):** [Dots-And-Boxes-AI](https://github.com/Mohamed-Tamer-Ai/Dots-And-Boxes-AI)
- 📜 **Architecture Contract (عقد المعمارية وتسمية الوحدات):** [CONTRACT.md](./CONTRACT.md)
- 🚀 **Main Entry Point (نقطة تشغيل النظام):** [main.py](./main.py)
- 📄 **Project Summary PDF (ملخص المشروع):** [Dots and Boxes.pdf](./docs/Dots%20and%20Boxes.pdf)
- 📘 **Line-by-Line Arabic Code Guide (شرح الكود سطر سطر):** [شرح_Dots_and_Boxes_سطر_سطر.pdf](./docs/شرح_Dots_and_Boxes_سطر_سطر.pdf)

---

## 📑 Table of Contents (فهرس المحتويات)
1. [نظرة عامة، توصيف المشكلة، وأهداف المشروع (Project Overview, Problem Statement & Objectives)](#-1-نظرة-عامة-توصيف-المشكلة-وأهداف-المشروع-project-overview-problem-statement--objectives)
2. [توصيف بيئة اللعب وتمثيل الفضاء البحثي (Game Environment, PEAS & State Space Formulation)](#-2-توصيف-بيئة-اللعب-وتمثيل-الفضاء-البحثي-game-environment-peas--state-space-formulation)
3. [البنية المعمارية للنظام وهندسة البرمجيات (System Architecture, Clean Contract & Tech Stack)](#-3-البنية-المعمارية-للنظام-وهندسة-البرمجيات-system-architecture-clean-contract--tech-stack)
4. [خوارزميات الذكاء الاصطناعي والبحث التنافسي (Adversarial Search: Minimax, Alpha-Beta & Heuristics)](#-4-خوارزميات-الذكاء-الاصطناعي-والبحث-التنافسي-adversarial-search-minimax-alpha-beta--heuristics)
5. [أنماط اللعب وواجهات المستخدم المزدوجة (Play Modes & Dual UI: Tkinter GUI & CLI)](#-5-أنماط-اللعب-وواجهات-المستخدم-المزدوجة-play-modes--dual-ui-tkinter-gui--cli)
6. [الاختبارات القياسية وتقييم أداء الذكاء الاصطناعي (Verification Suite & AI Performance Benchmarks)](#-6-الاختبارات-القياسية-وتقييم-أداء-الذكاء-الاصطناعي-verification-suite--ai-performance-benchmarks)
7. [هيكل المستودع وتوصيف الملفات (Repository Structure & Modules Breakdown)](#-7-هيكل-المستودع-وتوصيف-الملفات-repository-structure--modules-breakdown)
8. [دليل التشغيل السريع والأوامر (Installation, Quick-Start & Execution Guide)](#-8-دليل-التشغيل-السريع-والأوامر-installation-quick-start--execution-guide)
9. [فريق العمل والإشراف الأكاديمي (Project Team — Team #3 & Academic Supervision)](#-9-فريق-العمل-والإشراف-الأكاديمي-project-team--team-3--academic-supervision)

---

## 📌 1. نظرة عامة، توصيف المشكلة، وأهداف المشروع (Project Overview, Problem Statement & Objectives)

```math
\text{Immutable State} \rightarrow \text{Legal Actions + Move Ordering} \rightarrow \text{Depth-Limited Minimax }(\alpha\text{-}\beta) \rightarrow \text{Heuristic Evaluation} \rightarrow \text{Optimal Move}
```

### 1.1 توصيف المشكلة البحثية في الذكاء الاصطناعي (Problem Statement)
*تُمثل لعبة **Dots and Boxes** تحدياً كلاسيكياً في مجال البحث التنافسي (`Adversarial Search`) ونظرية الألعاب (`Game Theory`)؛ نظراً لخصائصها التفرعية وقواعد الأدوار المتتالية التي تجعل البحث الساذج غير عملي في الوقت الحقيقي:*

| # | التحدي الهندسي والبحثي (Key Challenge) | المفهوم في الذكاء الاصطناعي (AI Concept) | التحليل التفصيلي بالعربية |
| :-: | :--- | :--- | :--- |
| **1** | **ضخامة شجرة البحث**<br/>*(State-Space Explosion)* | `High Branching Factor` ($24! \approx 6.2 \times 10^{23}$) | تحتوي الرقعة ($3 \times 3$) على $24$ ضلعاً متاحاً في البداية، مما يولّد شجرة بحث ضخمة يستحيل استكشافها بالكامل حتى النهاية (`Full-Depth Search`) دون تحديد عمق البحث وتقليم الفروع. |
| **2** | **عدم تناوب الأدوار التقليدي**<br/>*(Non-Alternating Turns)* | `Dynamic Turn Transitions` (`MAX → MAX` / `MIN → MIN`) | على عكس ألعاب مثل الشطرنج أو `Tic-Tac-Toe`، اللاعب الذي يُكمل الضلع الرابع لصندوق يحصل على **نقطة ودور إضافي فوري (`Extra Turn`)**، مما يتطلب استعلاماً ديناميكياً عن صاحب الدور في كل عقدة داخل الشجرة. |
| **3** | **تأثير الأفق عند تحديد العمق**<br/>*(Horizon Effect at Depth Limit)* | `Heuristic State Evaluation` | عند إيقاف البحث عند عمق محدد (`Depth Limit`)، قد يترك اللاعب صندوقاً مرسوماً من $3$ أضلاع للخصم في الحركة التالية مباشرةً؛ لذا لا يكفي حساب النقاط الحالية فقط دون تقييم التهديدات الفورية. |
| **4** | **زمن الاستجابة في اللعب التفاعلي**<br/>*(Real-Time Decision Latency)* | `Alpha-Beta Pruning` & `Move Ordering` | يحتاج المستخدم البشري إلى استجابة سريعة وسلسة من الـ `AI` (أقل من ثانية في المتوسط)؛ والبحث بدون تقليم وترتيب ذكي للحركات يستهلك أضعاف الوقت في فروع غير مؤثرة. |
| **5** | **الاعتمادية وفصل الطبقات البرمجية**<br/>*(Tight Coupling Risk)* | `Clean Architecture` & `Interface Segregation` | خلط كود خوارزمية `Minimax` بتفاصيل المصفوفات الداخلية أو واجهة الرسم يصعّب الاختبار والتطوير الجماعي؛ مما يستدعي فصل الطبقات عبر عقد برمجي صارم (`Game Contract`). |

### 1.2 أهداف المشروع (Project Objectives)
- **الهدف العام (`General Objective`):** تصميم وتطوير لعبة **Dots and Boxes** تفاعلية مدعومة بوكيل ذكاء اصطناعي تنافسي (`Adversarial AI Agent`) قادر على التخطيط المسبق واتخاذ قرارات مثلى بكفاءة زمنية عالية، مع توفير تجربة استخدام مزدوجة (`GUI & CLI`) وبنية برمجية معيارية قابلة للاختبار والتوسع.

| # | الهدف التفصيلي (Specific Objective) | التوصيف التقني (Technical Specification) | التوصيف الهندسي بالعربية |
| :-: | :--- | :--- | :--- |
| **1** | **🧠 بناء محرك قرار تنافسي دقيق**<br/>*(Adversarial Decision Engine)* | `Depth-Limited Minimax` supporting chained bonus turns via `game.player(state)` | تطوير خوارزمية `Minimax` محددة العمق تدعم تعاقب الأدوار غير المنتظم عند إغلاق الصناديق دون افتراض التناوب الثابت بين `MAX` و `MIN`. |
| **2** | **⚡ تسريع البحث دون فقدان الدقة**<br/>*(Lossless Search Optimization)* | `Alpha-Beta Pruning` + `Immediate-Utility Move Ordering` ($17.3\times$ faster) | دمج التقليم `Alpha-Beta` مع ترتيب الحركات الواعدة أولاً لتقليص عدد العقد المفحوصة وتسريع القرار بمقدار $17.3$ ضعفاً مع تطابق النتيجة المثلى $100\%$. |
| **3** | **🎯 تصميم دالة تقييم استدلالية ذكية**<br/>*(Domain-Aware Heuristic)* | `Utility Difference` $\pm 0.5 \times$ `Capturable 3-Sided Boxes` | صياغة دالة `evaluate()` تقيس الفارق الحالي في الصناديق مضافاً إليه وزن استباقي ($0.5$) لكل صندوق مكتمل من $3$ جوانب حسب اللاعب صاحب الدور. |
| **4** | **🎚️ تدرج مستويات الصعوبة**<br/>*(Adaptive Difficulty Scaling)* | `Easy` (`depth=1, 40% random`), `Medium` (`depth=3`), `Hard` (`depth=5`) | توفير $3$ مستويات صعوبة متوازنة عبر التحكم في عمق البحث (`Search Depth`) ونسبة العشوائية (`Random Chance`) لتناسب المبتدئين والمحترفين. |
| **5** | **🎨 توفير واجهة رسومية ونصية متكاملة**<br/>*(Dual Interactive Frontends)* | `Tkinter Mobile-Style GUI` & `Unicode CLI` sharing identical UI methods | بناء واجهة رسومية أنيقة (`GUI`) وواجهة طرفية (`CLI`) تتشاركان نفس البروتوكول البرمجي (`show_state`, `get_move`, `show_message`, `show_winner`). |
| **6** | **🧪 التحقق الصارم وقياس الأداء**<br/>*(Automated Testing & Benchmarking)* | `Unit Tests`, `200 Random Simulations`, `Nim Proof`, & `Speed/Strength Benchmark` | التحقق الآلي من سلامة القواعد وعدم قابلية الحالة للتعديل (`Immutability`)، ومطابقة قرارات `Alpha-Beta` مع `Minimax` الصريح، وقياس سرعة وقوة كل مستوى. |

---

## 🌐 2. توصيف بيئة اللعب وتمثيل الفضاء البحثي (Game Environment, PEAS & State Space Formulation)

### 2.1 خصائص بيئة الوكيل الذكي (PEAS & Environment Properties)
تُصنف بيئة لعبة **Dots and Boxes** وفق معايير الذكاء الاصطناعي الأكاديمية (مرجع *Russell & Norvig — Artificial Intelligence: A Modern Approach*) كالتالي:

| الخاصية البيئية (Property) | التصنيف في المشروع (Classification) | التفسير العلمي في سياق اللعبة |
| :--- | :--- | :--- |
| **Observability (قابلية الملاحظة)** | **`Fully Observable`** *(مرئية بالكامل)* | يرى الوكيل الذكي حالة الرقعة كاملةً (جميع الأضلاع الأفقية والرأسية، ملكية الصناديق، النقاط، وصاحب الدور) في كل لحظة دون أي معلومات مخفية. |
| **Determinism (الحتمية)** | **`Deterministic`** *(حتمية)* | رسم أي ضلع قانوني `action` في حالة معينة `state` يؤدي دائماً وبشكل حتمي إلى حالة تالية واحدة ومحددة `result(state, action)` بدون أي عنصر حظ في البيئة. |
| **Agents & Payoff (تعدد الوكلاء والعائد)** | **`Multi-Agent, Competitive, Zero-Sum`** *(تنافسية صفرية المجموع)* | لاعبان متنافسان ($p_1, p_2$)؛ مكسب أي لاعب في فارق الصناديق يساوي تماماً خسارة الطرف الآخر: $\text{Utility}(s, 1) = -\text{Utility}(s, 2)$. |
| **Dynamics & State Space (طبيعة الفضاء)** | **`Static, Discrete, Finite`** *(ثابتة، متقطعة، ومحدودة)* | لا تتغير الرقعة أثناء تفكير الوكيل، وتنتهي كل مباراة حتماً بعد رسم **$24$ ضلعاً** بالضبط وتوزيع **$9$ صناديق**. |

### 2.2 الصياغة الرياضية لمسألة البحث (Formal Search Problem Formulation)

```text
      0   1   2   3   (Columns: c)
  0   •───•   •   •     ───  ضلع أفقي Horizontal Edge: ('H', r, c) يبدأ من النقطة (r, c) ويتجه يميناً
      │ 1 │             │    ضلع رأسي Vertical Edge:   ('V', r, c) يبدأ من النقطة (r, c) ويتجه لأسفل
  1   •───•   •   •
                        مثال الصندوق العلوي الأيسر Box (0, 0) تحيط به 4 أضلاع:
  2   •   •   •   •     - أعلى: ('H', 0, 0)    - أسفل: ('H', 1, 0)
                        - يسار: ('V', 0, 0)    - يمين: ('V', 0, 1)
  3   •   •   •   •
(Rows: r)
```

| مكون صياغة المسألة (Component) | التمثيل البرمجي في الكود (`Code Representation`) | الشرح التفصيلي بالعربية |
| :--- | :--- | :--- |
| **1. الحالة الابتدائية (`Initial State`)** | `game.initial_state()` $\rightarrow$ `State` فارغ (`scores=(0,0)`, `player=1`) | رقعة $3 \times 3$ صناديق خالية تماماً من أي أضلاع مرسومة ($24$ ضلعاً قيمتها `0`)، والنتيجة `(0, 0)`، ويبدأ اللاعب رقم `1`. |
| **2. تمثيل الحالة (`Immutable State`)** | `@dataclass(frozen=True) class State` في `game/state.py` | كائن غير قابل للتعديل (`Immutable`) يتكون من `tuples` متداخلة: `h_edges` بحجم $4 \times 3$، و `v_edges` بحجم $3 \times 4$، و `boxes` بحجم $3 \times 3$ (`0` فارغ أو `1`/`2` المالك)، و `scores`، و `player`. |
| **3. دالة اللاعب الحالي (`Player Function`)** | `game.player(state)` $\rightarrow$ `1` أو `2` | تُرجع رقم اللاعب صاحب الدور الحالي؛ ولا يتم افتراض التبديل التلقائي للأدوار نظراً لقاعدة الدور الإضافي عند إغلاق صندوق. |
| **4. الأفعال القانونية (`Legal Actions`)** | `game.actions(state)` $\rightarrow$ `list[tuple[str, int, int]]` | قائمة بكل الأضلاع غير المرسومة حالياً بصيغة `('H', r, c)` للأضلاع الأفقية ($0 \le r \le 3,\; 0 \le c < 3$) و `('V', r, c)` للرأسية ($0 \le r < 3,\; 0 \le c \le 3$). |
| **5. نموذج الانتقال (`Transition Model`)** | `game.result(state, action)` $\rightarrow$ `New State` | يتحقق من قانونية الحركة، ويرسم الضلع في نسخة جديدة، ويفحص الصناديق المجاورة (`_adjacent_boxes` — صندوق واحد أو صندوقان)؛ فإذا اكتملت أضلاعها الأربعة تُسجل باسم اللاعب الحالي ويحتفظ بدوره، وإلا ينتقل الدور للخصم (`3 - player`). |
| **6. اختبار النهاية (`Terminal Test`)** | `game.is_terminal(state)` $\rightarrow$ `bool` | تنتهي اللعبة عندما يتم امتلاك جميع الصناديق التسعة: $\text{scores}[0] + \text{scores}[1] == 9$ (أي بعد رسم الـ $24$ ضلعاً). |
| **7. دالة المنفعة (`Utility Function`)** | `game.utility(state, player)` $\rightarrow$ `int` $\in [-9, +9]$ | تحسب صافي تفوق اللاعب في عدد الصناديق: $\text{Utility}(s, p) = \text{OwnBoxes}(p) - \text{OpponentBoxes}(3-p)$. |

---

## 🏗️ 3. البنية المعمارية للنظام وهندسة البرمجيات (System Architecture, Clean Contract & Tech Stack)

يعتمد المشروع على معمارية معيارية صارمة (**`Contract-Driven Modular Architecture`**) موثقة في ملف [`CONTRACT.md`](./CONTRACT.md)، تضمن الفصل التام بين القواعد (`Game Rules`)، الذكاء الاصطناعي (`AI Search`)، التحكم في سير المباراة (`Controller`)، وواجهات التفاعل (`CLI / GUI`):

```mermaid
flowchart LR
    subgraph Entry["1. Entry Point"]
        MAIN["main.py<br/>UI, Mode & Difficulty Menus"]
    end

    subgraph UI["2. Dual User Interfaces (ui/)"]
        GUI["ui/gui.py<br/>Tkinter Mobile-Style Window<br/>(Burgundy & Beige Theme)"]
        CLI["ui/cli.py<br/>Interactive Unicode Terminal<br/>(Input Parser & Validation)"]
    end

    subgraph CoreLoop["3. Game Controller & Players"]
        LOOP["controller/game_loop.py<br/>play_game() & GameRestart"]
        BASE["players/base_player.py<br/>Abstract BasePlayer"]
        HUMAN["players/human_player.py<br/>HumanPlayer (via ui.get_move)"]
        AI_P["players/ai_player.py<br/>AIPlayer (Difficulty + Minimax)"]
    end

    subgraph AIEngine["4. Adversarial AI Engine (ai/)"]
        MM["ai/minimax.py<br/>Depth-Limited Minimax<br/>Alpha-Beta & Move Ordering"]
        EVAL["ai/evaluation.py<br/>Heuristic Evaluation<br/>(Capturable 3-Sided Boxes)"]
        DIFF["ai/difficulty.py<br/>DIFFICULTY_LEVELS<br/>(Easy / Medium / Hard)"]
    end

    subgraph Domain["5. Game Domain & Contract (game/)"]
        ABC["game/game_interface.py<br/>Abstract Game (6 Methods)"]
        DAB["game/dots_and_boxes.py<br/>DotsAndBoxes Rules Engine"]
        STATE["game/state.py & constants.py<br/>Frozen Immutable State"]
    end

    MAIN --> GUI
    MAIN --> CLI
    MAIN --> LOOP
    LOOP --> GUI
    LOOP --> CLI
    BASE --> HUMAN
    BASE --> AI_P
    LOOP --> HUMAN
    LOOP --> AI_P
    HUMAN -->|"get_move()"| GUI
    HUMAN -->|"get_move()"| CLI
    AI_P --> DIFF
    AI_P --> MM
    MM --> EVAL
    LOOP -->|"Only 6 Contract Methods"| ABC
    MM -->|"Only 6 Contract Methods"| ABC
    EVAL -->|"Only 6 Contract Methods"| ABC
    DAB -.->|"Implements"| ABC
    DAB --> STATE
```

### 💻 القواعد المعمارية الذهبية والتقنيات المستخدمة (Golden Architectural Rules & Stack)

| الطبقة البرمجية (Layer) | الوحدات والتقنيات (`Modules & Tech`) | القاعدة الهندسية في المشروع (Architectural Principle) |
| :--- | :--- | :--- |
| **1. عقد اللعبة المجرد**<br/>*(Game Interface Contract)* | `abc.ABC`, `Game` (`6 abstract methods`) | يتواصل محرك الذكاء الاصطناعي (`ai/`) وحلقة اللعب (`controller/`) مع اللعبة **حصرياً** عبر الدوال الست: `initial_state`, `player`, `actions`, `result`, `is_terminal`, `utility` دون لمس الحقول الداخلية للرقعة. |
| **2. ثبات الحالة**<br/>*(State Immutability)* | `@dataclass(frozen=True)`, Nested `tuple`s | الكائن `State` غير قابل للتعديل مطلقاً؛ دالة `result(state, action)` تُنشئ حالة جديدة كلياً مما يمنع أخطاء التعديل الجانبي (`Side-Effect Bugs`) أثناء البحث التراجعي في شجرة `Minimax`. |
| **3. استقلالية اللاعبين**<br/>*(Polymorphic Players)* | `BasePlayer`, `HumanPlayer`, `AIPlayer` | تطبيق مبدأ تعدد الأشكال (`Polymorphism`) عبر الدالة الموحدة `choose_action(game, state)`، مما يسمح بتشغيل `Human vs Human` أو `Human vs AI` أو `AI vs AI` بنفس حلقة `play_game()` دون أي تغيير. |
| **4. تبديل الواجهات بسلاسة**<br/>*(Pluggable UI Protocol)* | `Python 3`, `tkinter.Canvas`, `Unicode CLI` | تشترك `ui/gui.py` و `ui/cli.py` في نفس التواقيع (`show_state`, `show_message`, `show_winner`, `get_move`)، مع استيراد `tkinter` عند الطلب فقط (`Lazy Import`) حتى تعمل الواجهة النصية في أي بيئة بدون شاشة عرض. |

---

## 🧠 4. خوارزميات الذكاء الاصطناعي والبحث التنافسي (Adversarial Search: Minimax, Alpha-Beta & Heuristics)

### 4.1 خوارزمية `Depth-Limited Minimax` مع دعم الأدوار المتتالية (`Bonus Turns`)
في خوارزمية `Minimax` القياسية، تتناوب المستويات دائماً بين `MAX` و `MIN`. أما في **Dots and Boxes**، فإن إغلاق صندوق يمنح اللاعب **حركة إضافية فورية**؛ ولذلك يفحص محركنا في كل عقدة هوية اللاعب الفعلي عبر `game.player(state) == my_player`:
- إذا كان الدور لوكيل الذكاء الاصطناعي (`my_player`) $\leftarrow$ عقدة تعظيم (**`MAX Node`**) تختار القيمة الأعلى.
- إذا انتقل الدور للخصم $\leftarrow$ عقدة تقليل (**`MIN Node`**) تفترض أن الخصم سيختار الحركة الأسوأ لنا (الأفضل له).

```math
V(s, d) = \begin{cases}
\text{Utility}(s, p_{\text{AI}}) & \text{if } \text{is\_terminal}(s) \\
\text{Evaluate}(s, p_{\text{AI}}) & \text{if } d = 0 \\
\max_{a \in \text{Actions}(s)} V(\text{Result}(s, a), d - 1) & \text{if } \text{Player}(s) = p_{\text{AI}} \;\;(\text{MAX Node}) \\
\min_{a \in \text{Actions}(s)} V(\text{Result}(s, a), d - 1) & \text{if } \text{Player}(s) \neq p_{\text{AI}} \;\;(\text{MIN Node})
\end{cases}
```

```mermaid
flowchart TD
    ROOT["MAX Node (AI Turn - Depth d)<br/>Order Actions by Immediate Utility"]
    M1["Action A1: Completes a Box!<br/>Score +1 & Extra Turn Kept"]
    M2["Action A2: Neutral Edge<br/>No Box Completed -> Turn Passes"]
    M3["Action A3: Pruned Branch<br/>Skipped when value >= beta"]

    CHAIN_MAX["MAX Node Again! (AI Bonus Turn - Depth d-1)<br/>game.player(state) == my_player"]
    OPP_MIN["MIN Node (Opponent Turn - Depth d-1)<br/>game.player(state) != my_player"]
    LEAF["Depth = 0 or Terminal State<br/>evaluate(game, state, my_player)"]

    ROOT -->|"1st Tried (Move Ordering)"| M1
    ROOT -->|"2nd Tried"| M2
    ROOT -.->|"Alpha-Beta Cutoff"| M3
    M1 --> CHAIN_MAX
    M2 --> OPP_MIN
    CHAIN_MAX --> LEAF
    OPP_MIN --> LEAF
```

### 4.2 التقليم ألفا-بيتا وترتيب الحركات (`Alpha-Beta Pruning & Move Ordering`)
لتسريع البحث في شجرة تحتوي على ما يصل إلى $24$ فرعاً من الجذر (`ai/minimax.py`):
1. **معاملات التقليم (`Alpha & Beta Bounds`):**
   - **$\alpha$ (`Alpha`):** أفضل (أعلى) قيمة مضمونة يستطيع اللاعب `MAX` تحقيقها حتى الآن على المسار الحالي.
   - **$\beta$ (`Beta`):** أفضل (أقل) قيمة مضمونة يستطيع الخصم `MIN` فرضها حتى الآن على المسار الحالي.
   - يتم قطع الفرع فوراً (**`Pruning Cutoff`**) في عقدة `MAX` عندما تصبح `value >= beta`، وفي عقدة `MIN` عندما تصبح `value <= alpha` لأن الطرف الأعلى لن يسمح بالوصول لهذا الفرع أبداً.
2. **ترتيب الحركات الذكي (`Move Ordering — order_actions`):**
   - تعتمد كفاءة `Alpha-Beta` بشكل حاسم على استكشاف الحركات القوية أولاً!
   - تقوم الدالة `order_actions(game, state, actions, my_player)` بفرز الحركات المتاحة بناءً على المنفعة الفورية `game.utility(game.result(state, action), my_player)` تنازلياً لـ `MAX` وتصاعدياً لـ `MIN`.
   - بذلك تُفحص حركات إغلاق الصناديق (صندوقان ثم صندوق واحد) في البداية، مما يرفع سقف $\alpha$ مبكراً جداً ويحقق **تسريعاً فعلياً قدره $17.3\times$** دون أي تغيير في القرار النهائي!

### 4.3 دالة التقييم الاستدلالية (`Heuristic Evaluation Function`)
عند الوصول إلى حد العمق (`depth == 0`) في حالة غير نهائية، تُقدر الدالة `evaluate(game, state, player)` في [`ai/evaluation.py`](./ai/evaluation.py) جودة الموقف بوحدة **"الصناديق"** المتوافقة تماماً مع `game.utility()`:

```math
\text{Evaluate}(s, p) = \underbrace{\big(\text{Boxes}(p) - \text{Boxes}(3 - p)\big)}_{\text{Current Utility}} \;+\; \delta(s, p) \times 0.5 \times \underbrace{\text{CapturableBoxes}(s)}_{\text{Boxes with 3 Sides Drawn}}
```

حيث:
- $\text{CapturableBoxes}(s)$: عدد الصناديق التي تحتوي حالياً على **$3$ أضلاع مرسومة** ويمكن للاعب صاحب الدور إغلاقها فوراً في الحركة القادمة (تُحسب حصرياً عبر واجهة `Game` بحساب مجموع الزيادات الفورية في `utility` عبر الحركات المتاحة).
- $\delta(s, p) = +1$ إذا كان الدور الحالي للاعب $p$ (ميزة هجومية له)، و $\delta(s, p) = -1$ إذا كان الدور للخصم (عقوبة دفاعية تمنع الـ `AI` من إهداء صناديق جاهزة للخصم!).
- الوزن `CAPTURABLE_BOX_WEIGHT = 0.5`: يُعطي نصف نقطة لكل صندوق جاهز للأخذ لأنه فرصة شبه مؤكدة لكنها لم تُحسم نهائياً بعد داخل العمق المقطوع.

### 4.4 مستويات صعوبة الذكاء الاصطناعي (`AI Difficulty Levels`)
تم ضبط ثلاثة مستويات متدرجة في [`ai/difficulty.py`](./ai/difficulty.py) و [`players/ai_player.py`](./players/ai_player.py):

| المستوى (`Level`) | عمق البحث (`Search Depth`) | نسبة العشوائية (`Random Chance`) | السلوك الاستراتيجي للوكيل الذكي (AI Tactical Behavior) |
| :---: | :---: | :---: | :--- |
| **🟢 Easy**<br/>*(سهل)* | `depth = 1` | `40%` (`0.4`) | ينظر لحركة واحدة فقط للأمام، وفي $40\%$ من الأدوار يلعب حركة قانونية عشوائية؛ يلتقط الصناديق الجاهزة أحياناً لكنه يرتكب أخطاء تمنح المبتدئين فرصة الفوز. |
| **🟡 Medium**<br/>*(متوسط)* | `depth = 3` | `0%` (`0.0`) | يلتزم دائماً بقرار `Minimax + Alpha-Beta` لثلاث حركات للأمام؛ يقتنص السلاسل المتاحة ويتجنب فتح صناديق مجانية مباشرة للخصم، مع استجابة لحظية (`~47 ms`). |
| **🔴 Hard**<br/>*(صعب)* | `depth = 5` | `0%` (`0.0`) | يتعمق لخمس حركات متتالية للأمام شاملةً سلاسل الأدوار الإضافية وتبديلات التضحية (`Double-Cross / Chain Control`)، مما يجعله خصماً قوياً جداً بزمن متوسط أقل من ثانية (`~0.60 s`). |

---

## 🎮 5. أنماط اللعب وواجهات المستخدم المزدوجة (Play Modes & Dual UI: Tkinter GUI & CLI)

### 5.1 أنماط اللعب الثلاثة (`Supported Game Modes`)
يتيح ملف التشغيل الرئيسي [`main.py`](./main.py) ثلاثة أنماط متكاملة مع إمكانية إعادة اللعب أو العودة للقائمة الرئيسية في أي وقت:

| النمط (`Mode`) | الأطراف المتنافسة (`Players`) | خيارات الإعداد والتشغيل |
| :--- | :--- | :--- |
| **1. `Human vs Human`** | `HumanPlayer(ui)` ضد `HumanPlayer(ui)` | لاعبان بشريان يتناوبان اللعب محلياً على نفس الجهاز عبر النقر بالماوس (`GUI`) أو إدخال الإحداثيات (`CLI`). |
| **2. `Human vs AI`** | `HumanPlayer(ui)` ضد `AIPlayer(level)` | يختار المستخدم مستوى صعوبة الـ `AI` (`Easy` / `Medium` / `Hard`) ويحدد **من يبدأ اللعب أولاً** (`I play first` أو `AI plays first`). |
| **3. `AI vs AI`** | `AIPlayer(level_1)` ضد `AIPlayer(level_2)` | محاكاة آلية كاملة بين وكيلين بذكاء اصطناعي (بمستويين متماثلين أو مختلفين مثل `Hard vs Easy`) لمراقبة التكتيكات واختبار تفوق المستويات. |

### 5.2 مقارنة الواجهة الرسومية (`Tkinter GUI`) والواجهة النصية (`Terminal CLI`)

| الميزة التفاعلية (Feature) | الواجهة الرسومية `ui/gui.py` (`Tkinter Window`) | الواجهة الطرفية `ui/cli.py` (`Terminal CLI`) |
| :--- | :--- | :--- |
| **التصميم البصري (`Visual Theme`)** | تصميم بطاقات مستوحى من ألعاب الموبايل بألوان **`Burgundy, Beige, Cream & Gold`** مع خلفية متدرجة وظلال ناعمة. | رسم شبكي واضح بمحارف `Unicode` (`•`, `───`, `│`) مع ترقيم الصفوف والأعمدة من `0` إلى `3`. |
| **القوائم واختيار الإعدادات (`Menus`)** | قوائم رسومية مدمجة بالكامل داخل النافذة لاختيار النمط، الصعوبة، ومن يبدأ اللعب بأزرار دائرية كبيرة. | قوائم نصية مرقمة في الطرفية مع التحقق المستمر من صحة الاختيار وإعادة السؤال عند الإدخال الخاطئ. |
| **آلية إدخال الحركة (`Move Input`)** | التقاط أقرب ضلع قانوني لمؤشر الماوس ضمن مسافة `HIT_DISTANCE = 16px` مع **معاينة لونية شفافة (`Ghost Hover Preview`)** قبل النقر. | كتابة الأمر النصي `h ROW COL` (ضلع أفقي لليمين) أو `v ROW COL` (ضلع رأسي لأسفل)، مع أمر `help` للشرح و `q` للخروج. |
| **المؤثرات والتغذية الراجعة (`Feedback`)** | تلوين كل ضلع بلون اللاعب الذي رسمه، حركة نبض متدرجة (**`Pop-in Animation`**) عند الاستحواذ على صندوق، وإبراز بطاقة اللاعب صاحب الدور. | طباعة الحركة المنفذة، إشعار واضح عند الحصول على دور إضافي (`completed a box and plays again`)، وعرض النتيجة المحدثة. |
| **التحكم في الجلسة (`Session Control`)** | زر **`New Game`** في أي لحظة لإلغاء المباراة الحالية والعودة لقائمة الأنماط (عبر الاستثناء المخصص `GameRestart`)، وزر **`Quit`** للإغلاق الآمن. | سؤال المستخدم بعد انتهاء كل مباراة `Play again? (y/n)` مع معالجة نظيفة لـ `Ctrl+C` (`KeyboardInterrupt`). |

---

## 🧪 6. الاختبارات القياسية وتقييم أداء الذكاء الاصطناعي (Verification Suite & AI Performance Benchmarks)

### 6.1 القياسات الفعلية لسرعة البحث وأثر التقليم (`Measured AI Speed & Alpha-Beta Speedup`)
تم تنفيذ القياسات المرجعية عبر أداة [`tests/benchmark.py`](./tests/benchmark.py) على رقعة $3 \times 3$ القياسية ($24$ حركة في المباراة الكاملة):

| المؤشر المقاس (Benchmark Metric) | الإعدادات (`Configuration`) | متوسط زمن الحركة (`Avg Time / Move`) | أبطأ حركة (`Max Latency`) | الملاحظة الهندسية (Engineering Insight) |
| :--- | :--- | :---: | :---: | :--- |
| **مستوى `Easy`** | `depth = 1`, `40% random` | **`0.002 s`** (`2 ms`) | `0.008 s` | استجابة لحظية مناسبة تماماً للعب السريع والمبتدئين. |
| **مستوى `Medium`** | `depth = 3`, `Alpha-Beta + Order` | **`0.047 s`** (`47 ms`) | `0.171 s` | يبحث $3$ مستويات كاملة في أقل من جزء من عشرين من الثانية. |
| **مستوى `Hard`** | `depth = 5`, `Alpha-Beta + Order` | **`0.600 s`** (`600 ms`) | `3.247 s` | أبطأ حركة تكون في بداية اللعبة ($24$ فرعاً)، ثم يتسارع البحث كلما قَلّت الأضلاع المتبقية. |
| **أول حركة بدون تقليم (`Plain Minimax`)** | `depth = 3`, `prune=False` | **`3.13 s`** | — | استكشاف شامل لكل الفروع بدون أي قطع. |
| **أول حركة مع التقليم والترتيب (`Alpha-Beta`)** | `depth = 3`, `prune=True, order=True` | **`0.18 s`** | — | **أسرع بـ $17.3\times$** مع إرجاع نفس الحركة والقيمة المثلى تماماً! |

### 6.2 مصفوفة التحقق والاختبارات الآلية (`Automated Test Suites`)

| ملف الاختبار (`Test Module`) | نطاق التحقق (`Verification Scope`) | النتائج المؤكدة (`Verified Assertions`) |
| :--- | :--- | :--- |
| **[`tests/test_rules.py`](./tests/test_rules.py)** | **اختبار قواعد اللعبة وثبات الحالة**<br/>*(10 Unit Tests + 200 Full Random Games)* | • وراثة `DotsAndBoxes` الصحيحة من `Game` وبدء الرقعة بـ $24$ حركة قانونية فريدة.<br/>• عدم تعديل الحالة القديمة مطلقاً عند استدعاء `result()` (`State Immutability`).<br/>• انتقال الدور عند عدم إغلاق صندوق، والاحتفاظ بالدور عند إغلاق صندوق واحد أو صندوقين بحركة واحدة (`Double-Box Move`).<br/>• رفض الحركات المكررة أو خارج الحدود بـ `ValueError`.<br/>• محاكاة **$200$ مباراة عشوائية كاملة** والتأكد أن كل مباراة تنتهي بعد $24$ حركة بالضبط بمجموع $9$ صناديق و $\text{Utility}(s,1) = -\text{Utility}(s,2)$. |
| **[`tests/test_minimax.py`](./tests/test_minimax.py)** | **إثبات صحة `Minimax` و `Alpha-Beta` رياضياً**<br/>*(Mock `NimGame` & `CountingNim`, 1–15 Stones)* | • اختبار المحرك على لعبة `Nim` (سحب $1$–$3$ أحجار، ومن يسحب الحجر الأخير يفوز) لأن حلها الرياضي معروف مسبقاً (`stones % 4`).<br/>• إثبات أن `Minimax` يختار الحركة الرابحة دائماً في جميع الحالات من $1$ إلى $10$ أحجار.<br/>• إثبات تطابق قرار `Alpha-Beta` مع `Plain Minimax` وتطابق القيمة المثلى مع `Move Ordering` في جميع الحالات من $1$ إلى $15$ حجراً، مع خفض العقد المولّدة عند $15$ حجراً من **$12,639$** عقدة إلى **$3,992$** عقدة. |
| **[`tests/benchmark.py`](./tests/benchmark.py)** | **اختبار السرعة ودوري القوة بين المستويات**<br/>*(Speed Profiler & Head-to-Head Tournament)* | • قياس متوسط وأقصى زمن حركة لكل مستوى.<br/>• قياس معامل التسريع الفعلي لـ `Alpha-Beta` مقابل `Plain Minimax`.<br/>• إقامة مباريات آلية متبادلة البداية (`Sides Swapped`) بين `Hard` و `Medium` و `Easy` لإثبات تفوق المستويات الأعلى عمقاً في نسبة الفوز. |

---

## 📁 7. هيكل المستودع وتوصيف الملفات (Repository Structure & Modules Breakdown)

```text
Dots-And-Boxes-AI/
├── ai/                             # محرك الذكاء الاصطناعي والبحث التنافسي (Adversarial Search Package)
│   ├── __init__.py
│   ├── minimax.py                  # خوارزميات minimax_value, alphabeta_value, order_actions, minimax_decision
│   ├── evaluation.py               # دالة التقييم الاستدلالية evaluate() وحساب count_capturable_boxes()
│   └── difficulty.py               # إعدادات مستويات الصعوبة الثلاثة DIFFICULTY_LEVELS (easy, medium, hard)
├── game/                           # منطق وقواعد اللعبة وتمثيل الحالة (Core Game Domain)
│   ├── __init__.py
│   ├── constants.py                # الثوابت المشتركة: ROWS=3, COLS=3, HORIZONTAL='H', VERTICAL='V', EMPTY=0
│   ├── state.py                    # كلاس الحالة غير القابلة للتعديل State (@dataclass(frozen=True))
│   ├── game_interface.py           # الكلاس المجرد Game (العقد المكون من 6 دوال أساسية)
│   └── dots_and_boxes.py           # التطبيق الفعلي لقواعد اللعبة DotsAndBoxes(Game)
├── players/                        # تمثيل اللاعبين (Polymorphic Player Abstractions)
│   ├── __init__.py
│   ├── base_player.py              # الكلاس الأب BasePlayer مع واجهة choose_action(game, state)
│   ├── human_player.py             # اللاعب البشري HumanPlayer (يقرأ الحركة عبر ui.get_move)
│   └── ai_player.py                # وكيل الذكاء الاصطناعي AIPlayer (يربط الصعوبة بـ minimax_decision)
├── controller/                     # إدارة تدفق المباراة (Game Loop Controller)
│   ├── __init__.py
│   └── game_loop.py                # حلقة اللعب الرئيسية play_game() واستثناء إعادة التشغيل GameRestart
├── ui/                             # واجهات التفاعل مع المستخدم (Pluggable Frontends)
│   ├── __init__.py
│   ├── gui.py                      # الواجهة الرسومية Tkinter GUI بتصميم الموبايل وثيم Burgundy & Beige
│   └── cli.py                      # الواجهة الطرفية النصية Unicode CLI ومحلل الأوامر parse_action()
├── tests/                          # الاختبارات الآلية وقياس الأداء (Verification & Benchmarks)
│   ├── test_rules.py               # 10 اختبارات لقواعد اللعبة + محاكاة 200 مباراة عشوائية
│   ├── test_minimax.py             # اختبار صحة Minimax و Alpha-Beta و Move Ordering على لعبة Nim
│   └── benchmark.py                # قياس سرعة الحركات، أثر التقليم، ومباريات المقارنة بين المستويات
├── docs/                           # ملفات التوثيق والشرح بصيغة PDF (Documentation PDFs)
│   ├── Dots and Boxes.pdf          # ملخص فكرة المشروع والقواعد والذكاء الاصطناعي ومستويات الصعوبة
│   └── شرح_Dots_and_Boxes_سطر_سطر.pdf  # شرح الكود كامل سطر سطر بالعامية المصرية (29 صفحة)
├── CONTRACT.md                     # وثيقة العقد الهندسي المشترك وتسمية الوحدات للفريق
├── main.py                         # نقطة الدخول الرئيسية لاختيار الواجهة ونمط اللعب والصعوبة
├── .gitignore                      # استبعاد ملفات الكاش وبيئات التطوير (__pycache__, .vscode, .idea)
└── README.md                       # التوثيق الهندسي الشامل للمشروع (هذا الملف)
```

---

## 🚀 8. دليل التشغيل السريع والأوامر (Installation, Quick-Start & Execution Guide)

لا يحتاج المشروع إلى تثبيت أي مكتبات خارجية (`No pip install required`)؛ فهو يعمل مباشرةً باستخدام مكتبات **Python 3** القياسية (بما في ذلك `tkinter` المدمجة مع بايثون).

### 8.1 استنساخ المستودع والدخول للمجلد (`Clone Repository`)
```bash
git clone https://github.com/Mohamed-Tamer-Ai/Dots-And-Boxes-AI.git
cd Dots-And-Boxes-AI
```

### 8.2 تشغيل اللعبة (`Run the Game`)
يمكنك تشغيل اللعبة بثلاث طرق مرنة عبر [`main.py`](./main.py):

```bash
# 1. تشغيل الواجهة الرسومية مباشرةً (Recommended - Mobile-Style GUI Window)
python main.py gui

# 2. تشغيل واجهة الطرفية النصية مباشرةً (Terminal CLI Mode)
python main.py cli

# 3. التشغيل التفاعلي (يسألك عند البدء عن اختيار Terminal أو Window GUI)
python main.py
```

> **💡 طريقة إدخال الحركات أثناء اللعب:**
> - **في الواجهة الرسومية (`GUI`):** مرّر الماوس فوق أي ضلع فارغ بين نقطتين لمعاينته ثم انقر عليه لرسمه. يمكنك الضغط على **`New Game`** في أي وقت لبدء مباراة جديدة أو **`Quit`** للخروج.
> - **في الواجهة النصية (`CLI`):** أدخل الحركة بصيغة:
>   - `h ROW COL` لرسم ضلع أفقي يتجه **يميناً** من النقطة `(ROW, COL)` — مثال: `h 0 1`
>   - `v ROW COL` لرسم ضلع رأسي يتجه **لأسفل** من النقطة `(ROW, COL)` — مثال: `v 0 0`
>   - اكتب `help` لعرض التعليمات أو `q` لإنهاء اللعبة.

### 8.3 تشغيل الاختبارات وقياس أداء الذكاء الاصطناعي (`Run Tests & Benchmarks`)
```bash
# تشغيل اختبارات قواعد اللعبة ومحاكاة 200 مباراة كاملة
python tests/test_rules.py

# تشغيل اختبار التحقق من خوارزمية Minimax والتقليم Alpha-Beta على لعبة Nim
python tests/test_minimax.py

# تشغيل قياس سرعة المستويات ودوري المقارنة بينها (الافتراضي: 10 مباريات لكل مواجهة)
python tests/benchmark.py

# أو تحديد عدد المباريات لكل مواجهة (مثلاً 20 مباراة)
python tests/benchmark.py 20
```

---

## 👥 9. فريق العمل والإشراف الأكاديمي (Project Team — Team #3 & Academic Supervision)

**كلية الحاسبات والذكاء الاصطناعي — جامعة بنها (`Faculty of Computers and Artificial Intelligence — Benha University, BFCAI`)**  
*الفرقة الثالثة — قسم الذكاء الاصطناعي (`Third Year • Artificial Intelligence Department`)*

| # | اسم عضو الفريق بالكامل (Team Member Name) | English Name | Section (السكشن) | Sec. BN (الرقم) |
| :-: | :--- | :--- | :-: | :-: |
| **1** | **محمد اكرم عبد المجيد محمد عبد الحميد** | Mohamed Akram Abd El-Mageed | سكشن 3 | رقم 5 |
| **2** | **محمد تامر محمد على الشيخ** | Mohamed Tamer Mohamed Elsheikh | سكشن 3 | رقم 6 |
| **3** | **محمد صبحى ابراهيم على عيد** | Mohamed Sobhy Ibrahim Ali | سكشن 3 | رقم 10 |
| **4** | **محمود محمد محمود محمد ابراهيم** | Mahmoud Mohamed Mahmoud | سكشن 3 | رقم 14 |
| **5** | **مريم محمد محمد لطفى صالح** | Mariam Mohamed Mohamed Lotfy | سكشن 3 | رقم 16 |
| **6** | **معاذ ابراهيم عطيه عبد السلام** | Mooaz Ebrahiem Attia | سكشن 3 | رقم 17 |
| **7** | **هبه الله محمد على فارس** | Heba Allah Mohamed Ali Fares | سكشن 4 | رقم 5 |

---

<div align="center">
  <b>Academic Supervision (تحت إشراف):</b><br/>
  👩‍🏫 <b>Dr. Esraa Abdelhamid (د. إسراء عبد الحميد)</b> &nbsp;|&nbsp; 👩‍💻 <b>Eng. Menna Youssif (م. منة يوسف)</b><br/>
  <i>Artificial Intelligence Course — Faculty of Computers and Artificial Intelligence, Benha University (2026)</i>
</div>
