html_code = """<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>張釋之執法｜國二上 45分鐘課堂自學網站</title>
  <style>
    :root {
      --bg-paper: #f7f4ec;
      --bg-card: #ffffff;
      --ink-dark: #1f2421;
      --ink-muted: #5a635e;
      --primary: #1b4332;
      --primary-light: #e8f1ec;
      --accent: #b45309;
      --accent-light: #fef3c7;
      --crimson: #991b1b;
      --crimson-light: #fee2e2;
      --border: #dfd8c8;
      --shadow: 0 4px 16px rgba(31, 36, 33, 0.06);
      --radius: 14px;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", sans-serif;
      background-color: var(--bg-paper);
      color: var(--ink-dark);
      line-height: 1.75;
      padding-bottom: 48px;
    }

    .top-bar {
      position: sticky;
      top: 0;
      z-index: 100;
      background: rgba(27, 67, 50, 0.96);
      color: #fff;
      padding: 12px 20px;
      box-shadow: 0 2px 12px rgba(0, 0, 0, 0.15);
    }

    .top-bar-inner {
      max-width: 980px;
      margin: 0 auto;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .course-badge {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 10px;
    }

    .course-badge .tag {
      background: #d97706;
      color: #fff;
      font-size: 0.78rem;
      font-weight: 700;
      padding: 3px 10px;
      border-radius: 999px;
      letter-spacing: 0.5px;
    }

    .course-badge h1 {
      font-size: 1.15rem;
      font-weight: 700;
      letter-spacing: 1px;
    }

    .timer-box {
      display: flex;
      align-items: center;
      gap: 10px;
      background: rgba(255, 255, 255, 0.12);
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 0.92rem;
    }

    .timer-display {
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 1.15rem;
      font-weight: 700;
      color: #fde68a;
      min-width: 56px;
      text-align: center;
    }

    .timer-btn {
      background: rgba(255, 255, 255, 0.2);
      border: none;
      color: #fff;
      padding: 4px 10px;
      border-radius: 999px;
      font-size: 0.8rem;
      cursor: pointer;
    }

    .timer-btn:hover {
      background: rgba(255, 255, 255, 0.35);
    }

    .container {
      max-width: 980px;
      margin: 24px auto 0;
      padding: 0 16px;
    }

    .stage-nav {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      margin-bottom: 24px;
    }

    @media (max-width: 680px) {
      .stage-nav {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    .stage-tab {
      background: var(--bg-card);
      border: 2px solid var(--border);
      border-radius: var(--radius);
      padding: 12px 10px;
      text-align: center;
      cursor: pointer;
      transition: all 0.2s ease;
      box-shadow: var(--shadow);
    }

    .stage-tab:hover {
      border-color: var(--primary);
      transform: translateY(-2px);
    }

    .stage-tab.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #fff;
    }

    .stage-tab .step-num {
      font-size: 0.78rem;
      font-weight: 700;
      opacity: 0.85;
      display: block;
    }

    .stage-tab .step-title {
      font-size: 1rem;
      font-weight: 700;
      margin: 2px 0;
      display: block;
    }

    .stage-tab .step-time {
      font-size: 0.76rem;
      background: rgba(0, 0, 0, 0.06);
      padding: 2px 8px;
      border-radius: 999px;
      display: inline-block;
      margin-top: 4px;
    }

    .stage-tab.active .step-time {
      background: rgba(255, 255, 255, 0.2);
      color: #fde68a;
    }

    .stage-section {
      display: none;
    }

    .stage-section.active {
      display: block;
    }

    .card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 24px;
      margin-bottom: 20px;
      box-shadow: var(--shadow);
    }

    .card-header {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      border-bottom: 2px solid var(--primary-light);
      padding-bottom: 12px;
      margin-bottom: 18px;
    }

    .card-header h2 {
      font-size: 1.3rem;
      color: var(--primary);
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .hint-pill {
      font-size: 0.84rem;
      color: var(--accent);
      background: var(--accent-light);
      padding: 4px 12px;
      border-radius: 999px;
      font-weight: 600;
    }

    .info-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 16px;
      margin-bottom: 18px;
    }

    .info-box {
      background: #faf8f3;
      border-left: 4px solid var(--primary);
      border-radius: 10px;
      padding: 16px;
    }

    .info-box h3 {
      font-size: 1.05rem;
      color: var(--primary);
      margin-bottom: 8px;
    }

    .info-box ul {
      padding-left: 20px;
      font-size: 0.95rem;
      color: #333;
    }

    .info-box li {
      margin-bottom: 5px;
    }

    .shiji-5-table {
      width: 100%;
      border-collapse: collapse;
      margin-top: 10px;
      font-size: 0.93rem;
    }

    .shiji-5-table th, .shiji-5-table td {
      border: 1px solid var(--border);
      padding: 10px 12px;
      text-align: left;
    }

    .shiji-5-table th {
      background: var(--primary-light);
      color: var(--primary);
      width: 18%;
    }

    .para-block {
      background: #fcfbf7;
      border: 1.5px solid var(--border);
      border-radius: 12px;
      padding: 20px;
      margin-bottom: 22px;
    }

    .para-meta {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 12px;
    }

    .para-label {
      font-size: 0.9rem;
      font-weight: 700;
      color: var(--primary);
      background: var(--primary-light);
      padding: 4px 12px;
      border-radius: 8px;
    }

    .toggle-trans-btn {
      background: #fff;
      border: 1.5px solid var(--primary);
      color: var(--primary);
      padding: 5px 14px;
      border-radius: 999px;
      font-size: 0.86rem;
      font-weight: 600;
      cursor: pointer;
    }

    .toggle-trans-btn:hover, .toggle-trans-btn.open {
      background: var(--primary);
      color: #fff;
    }

    .classical-text {
      font-size: 1.32rem;
      line-height: 2.15;
      letter-spacing: 0.5px;
      color: #18181b;
      padding: 6px 4px;
    }

    .gloss-word {
      display: inline-block;
      border-bottom: 2.5px dashed #d97706;
      background: rgba(254, 243, 199, 0.65);
      padding: 0 4px;
      margin: 0 1px;
      border-radius: 5px;
      cursor: pointer;
      font-weight: 600;
    }

    .gloss-word:hover {
      background: #fde68a;
    }

    .gloss-word.selected {
      background: #d97706;
      color: #fff;
      border-bottom-color: #92400e;
    }

    .inline-gloss-box {
      margin-top: 12px;
      background: #fffbeb;
      border: 1.5px solid #f59e0b;
      border-left: 5px solid #d97706;
      border-radius: 10px;
      padding: 14px 16px;
    }

    .inline-gloss-empty {
      color: #92400e;
      font-size: 0.92rem;
    }

    .inline-gloss-content {
      display: none;
    }

    .inline-gloss-content.active {
      display: block;
    }

    .gloss-header-row {
      display: flex;
      flex-wrap: wrap;
      align-items: baseline;
      gap: 10px;
      margin-bottom: 6px;
    }

    .gloss-word-title {
      font-size: 1.35rem;
      font-weight: 800;
      color: var(--crimson);
    }

    .gloss-zhuyin {
      font-size: 0.95rem;
      color: #4b5563;
      background: #fff;
      border: 1px solid #e5e7eb;
      padding: 1px 10px;
      border-radius: 999px;
      font-weight: 600;
    }

    .gloss-pos {
      font-size: 0.85rem;
      color: var(--primary);
      background: var(--primary-light);
      padding: 1px 10px;
      border-radius: 999px;
      font-weight: 700;
    }

    .gloss-meaning {
      font-size: 1rem;
      color: #1f2937;
      font-weight: 600;
      margin-bottom: 4px;
    }

    .gloss-note {
      font-size: 0.9rem;
      color: #57534e;
      background: rgba(255, 255, 255, 0.8);
      padding: 6px 10px;
      border-radius: 6px;
      margin-top: 6px;
    }

    .translation-box {
      display: none;
      margin-top: 12px;
      background: var(--primary-light);
      border-left: 4px solid var(--primary);
      padding: 14px 16px;
      border-radius: 8px;
      font-size: 0.98rem;
      color: #1f2937;
      line-height: 1.8;
    }

    .translation-box.open {
      display: block;
    }

    .tone-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 14px;
      margin-bottom: 22px;
    }

    .tone-card {
      border: 1.5px solid var(--border);
      border-radius: 12px;
      padding: 16px;
      background: #fafaf8;
    }

    .tone-card h4 {
      font-size: 1.08rem;
      margin-bottom: 6px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .tone-badge {
      font-size: 0.78rem;
      padding: 2px 8px;
      border-radius: 999px;
      font-weight: 700;
    }

    .reframe-flow {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
      gap: 14px;
      margin-top: 12px;
    }

    .reframe-step {
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-radius: 10px;
      padding: 15px;
    }

    .reframe-step .step-tag {
      display: inline-block;
      background: var(--primary);
      color: #fff;
      font-size: 0.78rem;
      font-weight: 700;
      padding: 2px 10px;
      border-radius: 999px;
      margin-bottom: 8px;
    }

    .poly-item {
      background: #fcfbf7;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px 16px;
      margin-bottom: 12px;
    }

    .poly-sentence {
      font-size: 1.05rem;
      font-weight: 600;
      margin-bottom: 10px;
    }

    .poly-sentence span {
      color: var(--crimson);
      text-decoration: underline;
      font-weight: 800;
    }

    .poly-options {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .poly-opt-btn {
      background: #fff;
      border: 1.5px solid #cbd5e1;
      padding: 6px 14px;
      border-radius: 8px;
      font-size: 0.92rem;
      cursor: pointer;
    }

    .poly-opt-btn:hover {
      border-color: var(--primary);
      background: var(--primary-light);
    }

    .poly-opt-btn.correct {
      background: #dcfce7;
      border-color: #16a34a;
      color: #14532d;
      font-weight: 700;
    }

    .poly-opt-btn.wrong {
      background: #fee2e2;
      border-color: #dc2626;
      color: #7f1d1d;
    }

    .quiz-item {
      border: 1.5px solid var(--border);
      border-radius: 12px;
      padding: 18px;
      margin-bottom: 16px;
      background: #fff;
    }

    .quiz-item.answered-correct {
      border-color: #16a34a;
      background: #f0fdf4;
    }

    .quiz-item.answered-wrong {
      border-color: #dc2626;
      background: #fef2f2;
    }

    .quiz-q {
      font-size: 1.05rem;
      font-weight: 700;
      margin-bottom: 12px;
      color: #111827;
    }

    .quiz-options {
      display: grid;
      grid-template-columns: 1fr;
      gap: 8px;
    }

    .quiz-option {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      padding: 10px 14px;
      border: 1.5px solid #e5e7eb;
      border-radius: 9px;
      background: #fafafa;
      cursor: pointer;
      font-size: 0.96rem;
    }

    .quiz-option:hover {
      border-color: var(--primary);
      background: var(--primary-light);
    }

    .quiz-option input {
      margin-top: 4px;
      accent-color: var(--primary);
    }

    .quiz-explanation {
      display: none;
      margin-top: 12px;
      padding: 10px 14px;
      background: #fff;
      border-left: 4px solid var(--accent);
      border-radius: 6px;
      font-size: 0.92rem;
      color: #374151;
    }

    .quiz-explanation.show {
      display: block;
    }

    .action-row {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-top: 20px;
    }

    .btn-primary {
      background: var(--primary);
      color: #fff;
      border: none;
      padding: 12px 26px;
      border-radius: 999px;
      font-size: 1rem;
      font-weight: 700;
      cursor: pointer;
    }

    .btn-primary:hover {
      background: #143326;
    }

    .btn-secondary {
      background: #fff;
      color: var(--primary);
      border: 2px solid var(--primary);
      padding: 10px 22px;
      border-radius: 999px;
      font-size: 0.95rem;
      font-weight: 700;
      cursor: pointer;
    }

    .score-banner {
      display: none;
      background: linear-gradient(135deg, #1b4332, #2d6a4f);
      color: #fff;
      padding: 20px 24px;
      border-radius: var(--radius);
      margin-bottom: 20px;
      text-align: center;
    }

    .score-banner.show {
      display: block;
    }

    .score-big {
      font-size: 2.2rem;
      font-weight: 800;
      color: #fde68a;
      margin: 4px 0;
    }

    .site-footer {
      max-width: 980px;
      margin: 36px auto 0;
      padding: 18px 16px 0;
      border-top: 1px solid var(--border);
      text-align: center;
      color: var(--ink-muted);
      font-size: 0.88rem;
    }

    .designer-seal {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      margin-top: 8px;
      padding: 4px 14px;
      border: 1.5px solid var(--crimson);
      color: var(--crimson);
      background: #fffafa;
      border-radius: 6px;
      font-weight: 700;
      letter-spacing: 1px;
    }
  </style>
</head>
<body>

  <header class="top-bar">
    <div class="top-bar-inner">
      <div class="course-badge">
        <span class="tag">八年級上學期（國二上）｜翰林第三冊 L7</span>
        <h1>張釋之執法・45分鐘自主學習站</h1>
      </div>
      <div class="timer-box" title="一節課 45 分鐘進度計時">
        <span>⏱️ 課堂計時</span>
        <span id="timerDisplay" class="timer-display">45:00</span>
        <button id="timerToggleBtn" class="timer-btn" onclick="toggleTimer()">暫停</button>
        <button class="timer-btn" onclick="resetTimer()">重設</button>
      </div>
    </div>
  </header>

  <main class="container">
    <nav class="stage-nav" aria-label="自學關卡導覽">
      <div class="stage-tab active" onclick="switchStage(1, this)">
        <span class="step-num">關卡一</span>
        <span class="step-title">作者與《史記》</span>
        <span class="step-time">建議 5 分鐘</span>
      </div>
      <div class="stage-tab" onclick="switchStage(2, this)">
        <span class="step-num">關卡二</span>
        <span class="step-title">逐字點擊精讀</span>
        <span class="step-time">建議 15 分鐘</span>
      </div>
      <div class="stage-tab" onclick="switchStage(3, this)">
        <span class="step-num">關卡三</span>
        <span class="step-title">語氣與說服術</span>
        <span class="step-time">建議 12 分鐘</span>
      </div>
      <div class="stage-tab" onclick="switchStage(4, this)">
        <span class="step-num">關卡四</span>
        <span class="step-title">10題驗收測驗</span>
        <span class="step-time">建議 13 分鐘</span>
      </div>
    </nav>

    <section id="stage-1" class="stage-section active">
      <div class="card">
        <div class="card-header">
          <h2>📜 課前暖身：走進太史公的《史記》</h2>
          <span class="hint-pill">先認識作者與書體，讀文言文更有畫面！</span>
        </div>

        <div class="info-grid">
          <div class="info-box">
            <h3>🖋️ 作者：西漢 司馬遷</h3>
            <ul>
              <li><strong>字號背景</strong>：字子長，西漢夏陽人，繼承父職任<strong>太史令</strong>（掌管天文曆法與記載史事）。</li>
              <li><strong>生命轉折</strong>：因替戰敗投降匈奴的將領李陵辯護，觸怒漢武帝而下獄受<strong>宮刑</strong>。</li>
              <li><strong>發憤著述</strong>：出獄後任中書令，忍辱完成《史記》，實現「究天人之際，通古今之變，成一家之言」的志向。</li>
            </ul>
          </div>

          <div class="info-box">
            <h3>⚖️ 時代背景與關鍵詞</h3>
            <ul>
              <li><strong>漢文帝</strong>：西漢初年著名明君，與民休息，開創「文景之治」，性格寬厚、能察納雅言。</li>
              <li><strong>張釋之</strong>：字季，擔任<strong>廷尉</strong>（漢代掌管司法的最高長官），以公正守法、不畏強權著稱。</li>
              <li><strong>蹕（ㄅㄧˋ）</strong>：古代帝王出巡時，清道禁止行人通行的交通管制。</li>
            </ul>
          </div>
        </div>

        <h3 style="font-size: 1.08rem; color: var(--primary); margin: 14px 0 6px;">📚 《史記》在史學與文學上的地位</h3>
        <p style="font-size: 0.95rem; color: #374151; margin-bottom: 10px;">
          《史記》記載從黃帝到漢武帝約三千年的歷史，全書一百三十篇，是中國<strong>第一部紀傳體通史</strong>（也是正史之祖），開創「以人物為中心」的傳記文學先河：
        </p>

        <table class="shiji-5-table">
          <thead>
            <tr>
              <th>體例</th>
              <th>篇數</th>
              <th>記載內容與代表人物</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <th>本紀</th>
              <td>12 篇</td>
              <td>歷代帝王政績（破例將項羽、呂后列入，因為他們曾實際掌握天下政局）。</td>
            </tr>
            <tr>
              <th>表</th>
              <td>10 篇</td>
              <td>以表格形式排列各時期大事年表與侯王世系。</td>
            </tr>
            <tr>
              <th>書</th>
              <td>8 篇</td>
              <td>記載禮樂、天文、曆法、水利、經濟等典章制度。</td>
            </tr>
            <tr>
              <th>世家</th>
              <td>30 篇</td>
              <td>諸侯王國興衰（破例將孔子、陳涉列入，肯定其對文化或歷史的深遠影響）。</td>
            </tr>
            <tr>
              <th>列傳</th>
              <td>70 篇</td>
              <td><strong>本課〈張釋之馮唐列傳〉即屬此類</strong>，記錄將相、名臣至平民百姓的事蹟。</td>
            </tr>
          </tbody>
        </table>

        <div class="action-row" style="justify-content: flex-end;">
          <button class="btn-primary" onclick="goStage(2)">前往關卡二：逐字點擊精讀 ➔</button>
        </div>
      </div>
    </section>

    <section id="stage-2" class="stage-section">
      <div class="card">
        <div class="card-header">
          <h2>🔍 逐字點擊精讀：直接點選段落中的重點詞</h2>
          <span class="hint-pill">點哪一段的詞，解釋就出現在該段正下方！</span>
        </div>

        <div class="para-block" id="para-block-1">
          <div class="para-meta">
            <span class="para-label">第一段｜案發經過：橋下驚馬</span>
            <button class="toggle-trans-btn" onclick="toggleTrans(1, this)">👀 顯示白話語譯</button>
          </div>
          <div class="classical-text">
            釋之<span class="gloss-word" data-para="1" data-key="為">為</span><span class="gloss-word" data-para="1" data-key="廷尉">廷尉</span>。<span class="gloss-word" data-para="1" data-key="上">上</span><span class="gloss-word" data-para="1" data-key="行1">行</span>，出<span class="gloss-word" data-para="1" data-key="中渭橋">中渭橋</span>，有一人從橋下<span class="gloss-word" data-para="1" data-key="走1">走</span>出，<span class="gloss-word" data-para="1" data-key="乘輿">乘輿</span>馬驚。於是<span class="gloss-word" data-para="1" data-key="使1">使</span><span class="gloss-word" data-para="1" data-key="騎">騎</span>捕，<span class="gloss-word" data-para="1" data-key="屬之廷尉">屬之廷尉</span>。
          </div>

          <div class="inline-gloss-box" id="gloss-box-1">
            <div class="inline-gloss-empty" id="gloss-empty-1">
              👆 點擊上方第一段畫虛線的重點字詞，注音、詞性與字義會直接顯示在這裡。
            </div>
            <div class="inline-gloss-content" id="gloss-content-1">
              <div class="gloss-header-row">
                <span class="gloss-word-title" id="g-word-1"></span>
                <span class="gloss-zhuyin" id="g-zhuyin-1"></span>
                <span class="gloss-pos" id="g-pos-1"></span>
              </div>
              <div class="gloss-meaning" id="g-meaning-1"></div>
              <div class="gloss-note" id="g-note-1"></div>
            </div>
          </div>

          <div class="translation-box" id="trans-1">
            <strong>【第一段語譯】</strong>張釋之擔任廷尉。有一次，漢文帝出巡，經過中渭橋，有一個人突然從橋下跑出來，驚嚇到皇帝車駕的馬匹。於是皇上派遣騎兵逮捕他，把他交給廷尉審理治罪。
          </div>
        </div>

        <div class="para-block" id="para-block-2">
          <div class="para-meta">
            <span class="para-label">第二段｜審訊與判決：無心犯蹕</span>
            <button class="toggle-trans-btn" onclick="toggleTrans(2, this)">👀 顯示白話語譯</button>
          </div>
          <div class="classical-text">
            釋之<span class="gloss-word" data-para="2" data-key="治問">治問</span>。曰：「<span class="gloss-word" data-para="2" data-key="縣人">縣人</span>來，聞<span class="gloss-word" data-para="2" data-key="蹕">蹕</span>，<span class="gloss-word" data-para="2" data-key="匿">匿</span>橋下。久<span class="gloss-word" data-para="2" data-key="之_助">之</span>，以為<span class="gloss-word" data-para="2" data-key="行2">行</span>已過，<span class="gloss-word" data-para="2" data-key="即">即</span>出，見乘輿車騎，即<span class="gloss-word" data-para="2" data-key="走2">走</span><span class="gloss-word" data-para="2" data-key="耳">耳</span>。」廷尉<span class="gloss-word" data-para="2" data-key="奏當">奏當</span>：「一人犯蹕，<span class="gloss-word" data-para="2" data-key="當_判">當</span>罰金。」
          </div>

          <div class="inline-gloss-box" id="gloss-box-2">
            <div class="inline-gloss-empty" id="gloss-empty-2">
              👆 點擊上方第二段畫虛線的重點字詞，解釋會直接顯示在這裡（注意「行」字的讀音變化！）。
            </div>
            <div class="inline-gloss-content" id="gloss-content-2">
              <div class="gloss-header-row">
                <span class="gloss-word-title" id="g-word-2"></span>
                <span class="gloss-zhuyin" id="g-zhuyin-2"></span>
                <span class="gloss-pos" id="g-pos-2"></span>
              </div>
              <div class="gloss-meaning" id="g-meaning-2"></div>
              <div class="gloss-note" id="g-note-2"></div>
            </div>
          </div>

          <div class="translation-box" id="trans-2">
            <strong>【第二段語譯】</strong>張釋之審問那個人。那人說：「我是縣裡來的百姓，聽到皇上出巡清道的聲音，就躲在橋下。過了很久，以為出巡的隊伍已經過去了，便走出來，一看到皇上的車駕和騎兵，立刻就跑走了。」廷尉向皇上報告判決結果：「這個人觸犯禁止通行的命令，依法判處罰金。」
          </div>
        </div>

        <div class="para-block" id="para-block-3">
          <div class="para-meta">
            <span class="para-label">第三段｜全文轉折：文帝大怒</span>
            <button class="toggle-trans-btn" onclick="toggleTrans(3, this)">👀 顯示白話語譯</button>
          </div>
          <div class="classical-text">
            文帝怒曰：「此人<span class="gloss-word" data-para="3" data-key="親">親</span>驚吾馬，吾馬<span class="gloss-word" data-para="3" data-key="賴">賴</span>柔和，<span class="gloss-word" data-para="3" data-key="令">令</span>他馬，<span class="gloss-word" data-para="3" data-key="固">固</span>不<span class="gloss-word" data-para="3" data-key="敗傷">敗傷</span>我乎？<span class="gloss-word" data-para="3" data-key="而">而</span>廷尉<span class="gloss-word" data-para="3" data-key="乃">乃</span><span class="gloss-word" data-para="3" data-key="當之">當之</span>罰金！」
          </div>

          <div class="inline-gloss-box" id="gloss-box-3">
            <div class="inline-gloss-empty" id="gloss-empty-3">
              👆 點擊上方第三段畫虛線的重點字詞，解釋會直接顯示在這裡。
            </div>
            <div class="inline-gloss-content" id="gloss-content-3">
              <div class="gloss-header-row">
                <span class="gloss-word-title" id="g-word-3"></span>
                <span class="gloss-zhuyin" id="g-zhuyin-3"></span>
                <span class="gloss-pos" id="g-pos-3"></span>
              </div>
              <div class="gloss-meaning" id="g-meaning-3"></div>
              <div class="gloss-note" id="g-note-3"></div>
            </div>
          </div>

          <div class="translation-box" id="trans-3">
            <strong>【第三段語譯】</strong>漢文帝生氣地說：「這個人親自驚嚇到我的馬，幸虧我的馬性情溫順柔和，假使換成別的馬，難道不會摔傷我嗎？可是廷尉竟然只判他罰金！」
          </div>
        </div>

        <div class="para-block" id="para-block-4">
          <div class="para-meta">
            <span class="para-label">第四段｜據理力爭與明君納諫</span>
            <button class="toggle-trans-btn" onclick="toggleTrans(4, this)">👀 顯示白話語譯</button>
          </div>
          <div class="classical-text">
            釋之曰：「法<span class="gloss-word" data-para="4" data-key="者">者</span>，<span class="gloss-word" data-para="4" data-key="天子所與天下公共也">天子所與天下公共也</span>。今法如此而更<span class="gloss-word" data-para="4" data-key="重之">重之</span>，<span class="gloss-word" data-para="4" data-key="是">是</span>法不信<span class="gloss-word" data-para="4" data-key="於">於</span>民也。且<span class="gloss-word" data-para="4" data-key="方其時">方其時</span>，上<span class="gloss-word" data-para="4" data-key="使2">使</span><span class="gloss-word" data-para="4" data-key="立誅之">立誅之</span>則已。今既<span class="gloss-word" data-para="4" data-key="下">下</span>廷尉，廷尉，<span class="gloss-word" data-para="4" data-key="天下之平">天下之平</span>也，一<span class="gloss-word" data-para="4" data-key="傾">傾</span>而天下用法皆<span class="gloss-word" data-para="4" data-key="為_介">為</span>輕重，<span class="gloss-word" data-para="4" data-key="民安所措其手足">民安所措其手足</span>？<span class="gloss-word" data-para="4" data-key="唯">唯</span><span class="gloss-word" data-para="4" data-key="陛下">陛下</span>察之。」<span class="gloss-word" data-para="4" data-key="良久">良久</span>，上曰：「廷尉當<span class="gloss-word" data-para="4" data-key="是_對">是</span>也。」
          </div>

          <div class="inline-gloss-box" id="gloss-box-4">
            <div class="inline-gloss-empty" id="gloss-empty-4">
              👆 點擊上方第四段畫虛線的重點字詞，解釋會直接顯示在這裡（本段包含兩個經典判斷句！）。
            </div>
            <div class="inline-gloss-content" id="gloss-content-4">
              <div class="gloss-header-row">
                <span class="gloss-word-title" id="g-word-4"></span>
                <span class="gloss-zhuyin" id="g-zhuyin-4"></span>
                <span class="gloss-pos" id="g-pos-4"></span>
              </div>
              <div class="gloss-meaning" id="g-meaning-4"></div>
              <div class="gloss-note" id="g-note-4"></div>
            </div>
          </div>

          <div class="translation-box" id="trans-4">
            <strong>【第四段語譯】</strong>張釋之說：「法律，是天子要和天下百姓共同遵守的。現在法律規定如此，卻要加重他的罪罰，這樣法律就無法取信於民了。況且在當時，皇上假使立刻派人殺了他也就罷了；現在既然交給廷尉審理，廷尉是天下執法的標準，一旦偏斜不正，天下執法者都會跟著或輕或重地判案，百姓將把手腳放在哪裡（無所適從）呢？希望陛下明察這件事。」過了很久，皇上說：「廷尉的判決是正確的。」
          </div>
        </div>

        <div class="action-row">
          <button class="btn-secondary" onclick="goStage(1)">⬅ 回關卡一</button>
          <button class="btn-primary" onclick="goStage(3)">前往關卡三：語氣與說服術 ➔</button>
        </div>
      </div>
    </section>

    <section id="stage-3" class="stage-section">
      <div class="card">
        <div class="card-header">
          <h2>🎭 人物語氣光譜與「換框思考」說服術</h2>
          <span class="hint-pill">段考文意題＋高情商溝通秘訣</span>
        </div>

        <h3 style="font-size: 1.08rem; color: var(--primary); margin-bottom: 10px;">一、三個人物說話語氣對比</h3>
        <div class="tone-grid">
          <div class="tone-card">
            <h4>
              <span>🏃 縣人（犯人）</span>
              <span class="tone-badge" style="background: #e0f2fe; color: #0369a1;">惶恐無辜</span>
            </h4>
            <p style="font-size: 0.92rem; color: #374151;">
              <strong>代表句</strong>：「縣人來，聞蹕，匿橋下。久之，以為行已過，即出，見乘輿車騎，即走耳。」<br>
              <strong>筆法解析</strong>：句式短促、一連串動作交代清晰，呈現小老百姓面對官府審問時的緊張害怕，也證明他絕非蓄意行刺。
            </p>
          </div>

          <div class="tone-card">
            <h4>
              <span>👑 漢文帝（君王）</span>
              <span class="tone-badge" style="background: #fee2e2; color: #991b1b;">威嚴震怒 → 明理</span>
            </h4>
            <p style="font-size: 0.92rem; color: #374151;">
              <strong>代表句</strong>：「此人親驚吾馬，吾馬賴柔和，令他馬，固不敗傷我乎？而廷尉乃當之罰金！」<br>
              <strong>筆法解析</strong>：連用三個「馬」字與反詰激問，把皇上的憤怒表現得淋漓盡致；文末「良久」沉思後說「廷尉當是也」，展現明君從善如流的雅量。
            </p>
          </div>

          <div class="tone-card">
            <h4>
              <span>⚖️ 張釋