html_content = r'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>Quest & Partner DX - ビジュアルタイマー＆相棒育成</title>
<style>
  :root {
    --primary: #4f46e5;
    --primary-dark: #3730a3;
    --accent: #f59e0b;
    --danger: #ef4444;
    --success: #10b981;
    --card: rgba(255, 255, 255, 0.94);
    --text: #1f2937;
    --text-sub: #4b5563;
    --partner-color: #dc2626;
    --vt-color: #dc2626;
    --vt-glow: rgba(220, 38, 38, 0.55);
  }
  * { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
  body {
    margin: 0;
    font-family: 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', sans-serif;
    color: var(--text);
    padding-bottom: 84px;
    min-height: 100vh;
    background: #0f172a;
    overflow-x: hidden;
  }

  #bg-canvas {
    position: fixed;
    inset: 0;
    width: 100vw;
    height: 100vh;
    z-index: -1;
    pointer-events: none;
    display: block;
  }

  button {
    cursor: pointer; border: none; border-radius: 10px; font-weight: bold;
    font-family: inherit; transition: transform 0.1s, opacity 0.2s, box-shadow 0.2s;
  }
  button:active { transform: scale(0.96); }
  button:disabled { opacity: 0.45; cursor: not-allowed; }
  input, select, textarea {
    font-family: inherit; border: 2px solid #e5e7eb; border-radius: 10px;
    padding: 10px 12px; font-size: 15px; width: 100%; outline: none; background: #fff;
  }
  input:focus, select:focus { border-color: var(--primary); }

  /* タイトル画面 */
  #title-screen {
    position: fixed; inset: 0;
    background: radial-gradient(circle at 30% 20%, rgba(49, 46, 129, 0.92), rgba(15, 23, 42, 0.98));
    backdrop-filter: blur(6px);
    color: #fff; z-index: 1000; display: flex; flex-direction: column;
    align-items: center; justify-content: center; padding: 20px; overflow-y: auto;
  }
  .title-logo {
    font-size: 28px; font-weight: 900; text-align: center; letter-spacing: 1px;
    text-shadow: 0 4px 18px rgba(0,0,0,0.6); margin-bottom: 6px;
  }
  .title-sub { font-size: 13px; color: #c7d2fe; margin-bottom: 18px; text-align: center; }
  .title-card {
    background: rgba(255,255,255,0.13); backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.25); border-radius: 18px;
    padding: 18px; width: 100%; max-width: 440px;
    box-shadow: 0 12px 32px rgba(0,0,0,0.4);
  }
  .account-item {
    display: flex; align-items: center; justify-content: space-between;
    background: rgba(255,255,255,0.96); color: var(--text);
    padding: 10px 12px; border-radius: 12px; margin-bottom: 8px; gap: 8px;
  }
  .btn-start-main {
    background: linear-gradient(90deg, #f59e0b, #ea580c); color: #fff;
    padding: 12px 18px; font-size: 15px; box-shadow: 0 4px 12px rgba(245,158,11,0.45);
  }
  .sound-toggle-row {
    display: flex; justify-content: center; gap: 16px; margin-top: 14px; font-size: 13px;
  }
  .sound-pill {
    background: rgba(255,255,255,0.2); color: #fff; padding: 6px 14px; border-radius: 20px;
  }
  .sound-pill.active { background: #10b981; }

  /* リマインダーバナー */
  #reminder-banner {
    background: linear-gradient(90deg, #dc2626, #ea580c); color: #fff;
    padding: 9px 14px; font-size: 12px; font-weight: bold;
    display: none; align-items: center; justify-content: space-between; gap: 10px;
    position: sticky; top: 0; z-index: 90; box-shadow: 0 3px 10px rgba(220,38,38,0.35);
  }
  #reminder-banner button {
    background: #fff; color: #dc2626; padding: 5px 10px; font-size: 11px; white-space: nowrap;
  }

  /* ヘッダー */
  header {
    background: rgba(255, 255, 255, 0.92); backdrop-filter: blur(10px);
    padding: 10px 14px; display: flex; align-items: center;
    justify-content: space-between; box-shadow: 0 2px 10px rgba(0,0,0,0.12);
    gap: 6px;
  }
  .header-user { display: flex; align-items: center; gap: 8px; min-width: 0; }
  .title-badge-mini {
    display: inline-block; background: linear-gradient(90deg, #4f46e5, #7c3aed);
    color: #fff; font-size: 10px; padding: 2px 7px; border-radius: 99px; font-weight: 800;
  }
  .streak-badge {
    background: #fee2e2; color: #b91c1c; padding: 4px 8px; border-radius: 20px;
    font-weight: 800; font-size: 11px; border: 1px solid #fecaca; white-space: nowrap;
  }
  .coin-badge {
    background: #fef3c7; color: #b45309; padding: 4px 10px; border-radius: 20px;
    font-weight: 800; font-size: 12px; border: 1px solid #fde68a; white-space: nowrap;
  }

  .container { max-width: 600px; margin: 0 auto; padding: 14px; }
  .card {
    background: var(--card); backdrop-filter: blur(10px);
    border-radius: 16px; padding: 16px; margin-bottom: 14px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.12);
    border: 1px solid rgba(255,255,255,0.6);
  }
  .card-title {
    font-size: 16px; font-weight: 800; margin: 0 0 12px 0;
    display: flex; align-items: center; justify-content: space-between; gap: 8px;
  }

  /* 相棒ステージ */
  .partner-stage {
    background: linear-gradient(180deg, rgba(15, 23, 42, 0.38) 0%, rgba(15, 23, 42, 0.78) 100%);
    backdrop-filter: blur(4px);
    color: #fff;
    border-radius: 16px; padding: 16px; text-align: center; position: relative;
    overflow: hidden; border: 2px solid rgba(255, 255, 255, 0.35);
    box-shadow: 0 8px 24px rgba(0,0,0,0.25);
  }
  .partner-stage.active-focus {
    border-color: #fbbf24;
    box-shadow: 0 0 28px rgba(251, 191, 36, 0.75);
    animation: stagePulse 0.7s infinite alternate;
  }
  @keyframes stagePulse {
    from { box-shadow: 0 0 14px rgba(251, 191, 36, 0.45); }
    to { box-shadow: 0 0 32px rgba(251, 191, 36, 0.95); }
  }

  .stat-pill-row {
    display: flex; justify-content: center; gap: 8px; margin: 6px 0; flex-wrap: wrap;
  }
  .stat-pill {
    background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.28);
    padding: 3px 9px; border-radius: 99px; font-size: 11px; font-weight: 800;
  }

  .avatar-wrapper {
    width: 190px; height: 190px; margin: 4px auto; position: relative;
    display: flex; align-items: center; justify-content: center;
  }
  .avatar-wrapper.idle-bob {
    animation: idleBob 2.6s ease-in-out infinite;
  }
  @keyframes idleBob {
    0%, 100% { transform: translateY(0) scale(1); }
    50% { transform: translateY(-7px) scale(1.02); }
  }
  .avatar-wrapper.intense-dance {
    animation: intenseStep 0.38s cubic-bezier(.36,.07,.19,.97) infinite;
  }
  @keyframes intenseStep {
    0%   { transform: translate(0, 0) rotate(0deg) scale(1); }
    25%  { transform: translate(-10px, -14px) rotate(-6deg) scale(1.07); }
    50%  { transform: translate(0, 0) rotate(0deg) scale(0.97); }
    75%  { transform: translate(10px, -14px) rotate(6deg) scale(1.07); }
    100% { transform: translate(0, 0) rotate(0deg) scale(1); }
  }
  .wing-flap {
    transform-origin: center;
    animation: wingFlap 1.4s ease-in-out infinite alternate;
  }
  @keyframes wingFlap {
    0% { transform: scaleX(1) rotate(0deg); }
    100% { transform: scaleX(0.92) rotate(-3deg); }
  }
  .aura-spin {
    transform-origin: 100px 105px;
    animation: auraSpin 6s linear infinite;
  }
  @keyframes auraSpin {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
  }

  .fx-particle {
    position: absolute; font-size: 22px; pointer-events: none;
    animation: floatUp 0.95s ease-out forwards;
  }
  @keyframes floatUp {
    0% { opacity: 1; transform: translateY(0) scale(0.8); }
    100% { opacity: 0; transform: translateY(-50px) scale(1.35); }
  }

  .speech-bubble {
    background: rgba(255, 255, 255, 0.94); color: #1f2937;
    border-radius: 14px; padding: 8px 14px; font-size: 13px;
    font-weight: bold; margin: 6px auto 10px; max-width: 94%;
    box-shadow: 0 3px 10px rgba(0,0,0,0.2);
  }
  .exp-bar-bg {
    background: rgba(255,255,255,0.22); height: 11px; border-radius: 99px; overflow: hidden; margin: 5px 0;
  }
  .exp-bar-fill {
    background: linear-gradient(90deg, #f59e0b, #ef4444, #fbbf24);
    height: 100%; width: 0%; transition: width 0.4s ease;
  }

  .item-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 10px; }
  .item-btn {
    background: rgba(255,255,255,0.95); color: #1f2937; border: 1px solid #e5e7eb;
    padding: 8px 4px; border-radius: 12px;
    font-size: 11px; display: flex; flex-direction: column; align-items: center; gap: 2px;
  }

  /* =========================================================
     ビジュアルタイマー（60セグメント・タイムタイマー風）
  ========================================================= */
  .timer-box {
    background: rgba(17, 24, 39, 0.92); backdrop-filter: blur(10px);
    color: #fff; border-radius: 20px; padding: 16px 14px;
    text-align: center; margin-bottom: 14px;
    border: 1px solid rgba(255,255,255,0.18);
    box-shadow: 0 10px 28px rgba(0,0,0,0.32);
  }
  .timer-task-label {
    font-size: 14px; color: #f3f4f6; min-height: 22px; font-weight: 800; margin: 4px 0 8px;
  }
  .visual-timer-stage {
    position: relative;
    width: 272px;
    height: 272px;
    margin: 4px auto 10px;
    user-select: none;
    touch-action: none;
  }
  #visual-timer-svg {
    width: 100%;
    height: 100%;
    display: block;
    filter: drop-shadow(0 12px 24px rgba(0,0,0,0.55));
    cursor: pointer;
  }
  .vt-color-dots {
    display: flex; justify-content: center; align-items: center; gap: 8px; margin-bottom: 8px;
  }
  .vt-dot {
    width: 18px; height: 18px; border-radius: 50%; border: 2px solid rgba(255,255,255,0.4);
    padding: 0;
  }
  .vt-dot.active {
    border-color: #fff; transform: scale(1.18); box-shadow: 0 0 8px rgba(255,255,255,0.8);
  }
  .timer-prog-wrap {
    max-width: 340px; margin: 6px auto 4px;
  }
  .timer-prog-bg {
    background: rgba(255,255,255,0.18); height: 8px; border-radius: 99px; overflow: hidden;
  }
  .timer-prog-fill {
    background: linear-gradient(90deg, #10b981, #fbbf24);
    height: 100%; width: 0%; transition: width 0.3s ease;
  }
  .timer-prog-meta {
    display: flex; justify-content: space-between; font-size: 11px; color: #d1d5db; margin-top: 4px;
  }

  .quick-cats {
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin-bottom: 10px;
  }
  .quick-cat-btn {
    background: #eef2ff; color: #3730a3; padding: 10px 4px; font-size: 12px;
    border: 1px solid #c7d2fe; display: flex; flex-direction: column; align-items: center; gap: 3px;
  }
  .history-chips {
    display: flex; gap: 6px; overflow-x: auto; padding-bottom: 6px; margin-bottom: 10px;
  }
  .history-chip {
    background: #f3f4f6; color: #374151; border: 1px solid #d1d5db;
    padding: 6px 10px; border-radius: 20px; font-size: 12px; white-space: nowrap;
  }

  .quest-item {
    display: flex; align-items: center; justify-content: space-between;
    padding: 12px; border: 1px solid #e5e7eb; border-radius: 12px; margin-bottom: 8px;
    background: #fff; gap: 8px;
  }
  .quest-item.running { border: 2px solid #f59e0b; background: #fffbeb; }
  .quest-actions { display: flex; gap: 6px; flex-wrap: wrap; justify-content: flex-end; }
  .sched-badge {
    display: inline-block; background: #e0e7ff; color: #3730a3;
    font-size: 10px; font-weight: bold; padding: 2px 7px; border-radius: 6px; margin-right: 4px;
  }
  .quest-prog-bg {
    background: #e5e7eb; height: 7px; border-radius: 99px; overflow: hidden; margin-top: 6px;
  }
  .quest-prog-fill {
    background: linear-gradient(90deg, #4f46e5, #10b981);
    height: 100%; transition: width 0.3s ease;
  }
  .btn-locked-complete {
    background: #f3f4f6 !important;
    color: #4b5563 !important;
    border: 1px solid #d1d5db;
    padding: 7px 10px;
    font-size: 11px;
    font-variant-numeric: tabular-nums;
  }
  .reward-preview-box {
    background: #fffbeb; border: 1px dashed #f59e0b; border-radius: 10px;
    padding: 7px 10px; font-size: 11px; color: #92400e; font-weight: bold; margin-top: 6px;
  }
  .ticket-card {
    background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
    border: 2px dashed #f59e0b; border-radius: 12px; padding: 10px 12px;
    display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px;
  }

  /* トロフィー＆図鑑グリッド */
  .grid-2col {
    display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px;
  }
  .select-card {
    border: 2px solid #e5e7eb; border-radius: 12px; padding: 10px;
    background: #fff; display: flex; flex-direction: column; justify-content: space-between; gap: 6px;
  }
  .select-card.active { border-color: #10b981; background: #ecfdf5; }
  .select-card.locked { background: #f3f4f6; opacity: 0.72; }

  .sub-tabs {
    display: flex; gap: 6px; margin-bottom: 12px;
  }
  .sub-tab-btn {
    flex: 1; padding: 8px; font-size: 12px; background: #e5e7eb; color: #374151; border-radius: 10px;
  }
  .sub-tab-btn.active {
    background: var(--primary); color: #fff;
  }

  /* ログインボーナススタンプ */
  .login-grid {
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin: 12px 0;
  }
  .login-day-box {
    border: 2px solid #e5e7eb; border-radius: 10px; padding: 8px 4px; text-align: center;
    background: #f9fafb; font-size: 11px;
  }
  .login-day-box.claimed {
    border-color: #10b981; background: #d1fae5; color: #065f46;
  }
  .login-day-box.today {
    border-color: #f59e0b; background: #fef3c7; box-shadow: 0 0 10px rgba(245,158,11,0.5);
    transform: scale(1.03);
  }

  /* ボトムナビゲーション（6タブ） */
  .bottom-nav {
    position: fixed; bottom: 0; left: 0; right: 0;
    background: rgba(255,255,255,0.96); backdrop-filter: blur(10px);
    display: grid; grid-template-columns: repeat(6, 1fr);
    border-top: 1px solid #e5e7eb; padding: 5px 0; z-index: 80;
  }
  .nav-btn {
    background: none; color: var(--text-sub); font-size: 10px;
    display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 3px 0;
  }
  .nav-btn.active { color: var(--primary); }
  .nav-icon { font-size: 18px; }

  .tab-view { display: none; }
  .tab-view.active { display: block; }

  .chart-bars {
    display: flex; align-items: flex-end; justify-content: space-between;
    height: 140px; padding-top: 20px; gap: 8px; border-bottom: 2px solid #e5e7eb;
  }
  .bar-col { flex: 1; display: flex; flex-direction: column; align-items: center; height: 100%; justify-content: flex-end; }
  .bar-fill {
    width: 100%; max-width: 34px; background: linear-gradient(180deg, #6366f1, #4f46e5);
    border-radius: 6px 6px 0 0; min-height: 4px; transition: height 0.4s;
  }
  .bar-val { font-size: 10px; font-weight: bold; color: var(--text-sub); margin-bottom: 3px; }
  .bar-day { font-size: 11px; margin-top: 6px; color: var(--text-sub); }

  .modal-backdrop {
    position: fixed; inset: 0; background: rgba(0,0,0,0.68); z-index: 1100;
    display: none; align-items: center; justify-content: center; padding: 14px;
  }
  .modal-backdrop.open { display: flex; }
  .modal-box {
    background: #fff; border-radius: 18px; padding: 18px; width: 100%;
    max-width: 450px; max-height: 90vh; overflow-y: auto;
  }

  #evolution-overlay {
    position: fixed; inset: 0;
    background: radial-gradient(circle, rgba(254,240,138,0.95) 0%, rgba(245,158,11,0.85) 60%, rgba(15,23,42,0.95) 100%);
    z-index: 2000; display: none; flex-direction: column; align-items: center; justify-content: center;
    color: #fff; text-align: center; padding: 20px;
    animation: evoFlashIn 0.5s ease-out;
  }
  @keyframes evoFlashIn {
    0% { opacity: 0; transform: scale(0.85); }
    100% { opacity: 1; transform: scale(1); }
  }

  #toast {
    position: fixed; top: 64px; left: 50%; transform: translateX(-50%);
    background: #111827; color: #fff; padding: 10px 18px; border-radius: 99px;
    font-size: 13px; font-weight: bold; z-index: 2200; opacity: 0; pointer-events: none;
    transition: opacity 0.25s; box-shadow: 0 4px 14px rgba(0,0,0,0.3); white-space: nowrap;
  }
  #toast.show { opacity: 1; }
</style>
</head>
<body>

<canvas id="bg-canvas"></canvas>
<div id="toast"></div>

<!-- 進化演出オーバーレイ -->
<div id="evolution-overlay">
  <div style="font-size: 38px; font-weight: 900; color: #fef08a; text-shadow: 0 0 20px rgba(254,240,138,0.8); margin-bottom: 10px;">✨ EVOLUTION! ✨</div>
  <div id="evo-msg" style="font-size: 20px; font-weight: 800; margin-bottom: 20px;">相棒が新たな形態へ進化しました！</div>
  <div id="evo-avatar-box" style="margin-bottom: 20px;"></div>
  <button style="background: #fff; color: #b45309; padding: 12px 28px; font-size: 16px; box-shadow: 0 4px 16px rgba(0,0,0,0.4);" onclick="closeEvolutionOverlay()">育成に戻る！</button>
</div>

<!-- タイトル画面 -->
<div id="title-screen">
  <div class="title-logo">✨ Quest &amp; Partner DX</div>
  <div class="title-sub">毎日の集中とクエスト達成で、キミだけの相棒を育成しよう！</div>

  <div class="title-card">
    <div style="font-weight:800; margin-bottom:10px; font-size:15px;">👤 プレイヤー選択</div>
    <div id="account-list"></div>

    <div style="margin-top:14px; border-top:1px solid rgba(255,255,255,0.22); padding-top:14px;">
      <div style="font-size:13px; font-weight:bold; margin-bottom:8px;">＋ 新規プレイヤー作成</div>
      <input type="text" id="new-user-name" placeholder="プレイヤー名を入力 (例: りく、なおき、さく)" style="margin-bottom:8px;">
      <select id="new-user-route" style="margin-bottom:8px;">
        <option value="dragon">🐉 紅蓮ドラゴンルート（4段階進化）</option>
        <option value="spirit">🐱 もふもふ精霊ルート（4段階進化）</option>
        <option value="mecha">🤖 メカロボルート（4段階進化）</option>
        <option value="custom">🎨 オリジナルキャラ作成ルート</option>
      </select>
      <label style="display:flex; align-items:center; gap:8px; font-size:13px; margin-bottom:10px; cursor:pointer; background:rgba(255,255,255,0.14); padding:8px 10px; border-radius:10px;">
        <input type="checkbox" id="new-user-notif" checked style="width:18px; height:18px; margin:0;">
        <span>🔔 未達成クエストの定期通知をONにする</span>
      </label>
      <button class="btn-start-main" style="width:100%;" onclick="createAccount()">育成をはじめる！</button>
    </div>

    <div class="sound-toggle-row">
      <button id="title-bgm-btn" class="sound-pill active" onclick="toggleAudioSetting('bgm')">🎵 BGM: ON</button>
      <button id="title-se-btn" class="sound-pill active" onclick="toggleAudioSetting('se')">🔊 効果音: ON</button>
    </div>
  </div>
</div>

<!-- リマインダーバナー -->
<div id="reminder-banner">
  <span id="reminder-text">⚠️ 未達成クエストが残っています！</span>
  <button onclick="quickStartFirstPending()">⚡ 今すぐ開始</button>
</div>

<!-- ヘッダー -->
<header>
  <div class="header-user">
    <span id="hdr-avatar-mini" style="font-size:22px;">🐉</span>
    <div style="min-width:0;">
      <div style="font-weight:900; font-size:14px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;" id="hdr-username">プレイヤー</div>
      <span class="title-badge-mini" id="hdr-equipped-title">駆け出しの冒険者</span>
    </div>
  </div>
  <div style="display:flex; align-items:center; gap:5px;">
    <button class="streak-badge" onclick="openLoginBonusModal(true)" title="連続ログインボーナス確認">🔥<span id="hdr-streak">1</span>日</button>
    <span class="coin-badge">🪙 <span id="hdr-coins">0</span></span>
    <button style="background:#f3f4f6; padding:5px 8px; font-size:11px;" onclick="returnToTitle()">切替</button>
  </div>
</header>

<div class="container">

  <!-- TAB 1: ホーム -->
  <div id="tab-home" class="tab-view active">
    <div style="margin-bottom:14px;">
      <div class="partner-stage" id="partner-stage">
        <div style="display:flex; justify-content:space-between; align-items:center; font-size:12px; font-weight:bold;">
          <span id="partner-route-badge" style="background:var(--partner-color); color:#fff; padding:3px 10px; border-radius:99px;">ドラゴンルート</span>
          <span>Lv.<span id="partner-lv">1</span> / 形態 <span id="partner-stage-num">1</span>/4</span>
        </div>

        <div class="avatar-wrapper idle-bob" id="avatar-wrapper"></div>

        <div style="font-size:18px; font-weight:900; text-shadow:0 2px 8px rgba(0,0,0,0.6);" id="partner-name">紅蓮のベビードラゴン</div>
        <div class="stat-pill-row" id="partner-stats-row"></div>
        <div class="speech-bubble" id="partner-speech">「今日も灼熱の集中力で突き進もうぜ！」</div>

        <div style="display:flex; justify-content:space-between; font-size:11px; font-weight:bold;">
          <span>EXP: <span id="partner-exp">0</span> / <span id="partner-next-exp">100</span></span>
          <span id="partner-status-tag">待機中</span>
        </div>
        <div class="exp-bar-bg"><div class="exp-bar-fill" id="partner-exp-bar"></div></div>

        <div class="item-grid">
          <button class="item-btn" id="use-potechi" onclick="useItem('potechi')">
            <span>🥔 ポテチ (+30EXP)</span>
            <strong id="inv-potechi">所持: 0</strong>
          </button>
          <button class="item-btn" id="use-elixir" onclick="useItem('elixir')">
            <span>🧪 幻の薬 (+120EXP)</span>
            <strong id="inv-elixir">所持: 0</strong>
          </button>
          <button class="item-btn" id="use-switch5" onclick="useItem('switch5')">
            <span>🎮 Switch５ (+350EXP)</span>
            <strong id="inv-switch5">所持: 0</strong>
          </button>
        </div>
      </div>
    </div>

    <!-- ビジュアルタイマー（60セグメントリング＆デジタル液晶） -->
    <div class="timer-box">
      <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; margin-bottom:2px;">
        <span style="font-size:12px; color:#fbbf24; font-weight:bold;">⏱️ ビジュアル集中タイマー</span>
        <div class="vt-color-dots" style="margin:0;">
          <button class="vt-dot active" data-vt="red" style="background:#dc2626;" title="タイムレッド" onclick="setVisualTimerColor('red', this)"></button>
          <button class="vt-dot" data-vt="blue" style="background:#0284c7;" title="集中ブルー" onclick="setVisualTimerColor('blue', this)"></button>
          <button class="vt-dot" data-vt="green" style="background:#10b981;" title="エメラルド" onclick="setVisualTimerColor('green', this)"></button>
        </div>
      </div>
      <div class="timer-task-label" id="timer-current-task">クエストを選択してスタート！</div>

      <!-- 60分割ビジュアルタイマー本体 -->
      <div class="visual-timer-stage" id="visual-timer-stage">
        <svg id="visual-timer-svg" viewBox="0 0 300 300"></svg>
      </div>

      <div id="vt-hint-label" style="font-size:11px; color:#9ca3af; margin-bottom:6px;">
        🔴 残り時間に合わせて目盛りブロックが1つずつ消えていきます
      </div>

      <div class="timer-prog-wrap">
        <div class="timer-prog-bg"><div class="timer-prog-fill" id="timer-prog-fill"></div></div>
        <div class="timer-prog-meta">
          <span id="timer-elapsed-label">経過: 0秒 / 目標: 5分</span>
          <span id="timer-pct-label">0%</span>
        </div>
      </div>

      <div style="display:flex; justify-content:center; gap:8px; flex-wrap:wrap; margin-top:10px;">
        <button id="btn-timer-toggle" style="background:#10b981; color:#fff; padding:10px 22px; font-size:14px;" onclick="toggleTimer()">▶ スタート</button>
        <button style="background:#374151; color:#fff; padding:10px 14px; font-size:13px;" onclick="resetTimer()">↺ リセット</button>
        <button id="btn-bgm-mini" style="background:#4f46e5; color:#fff; padding:10px 14px; font-size:13px;" onclick="toggleAudioSetting('bgm')">🎵 BGM</button>
      </div>
    </div>

    <div class="card">
      <div class="card-title">
        <span>⚡ ワンタップ即スタート</span>
        <span style="font-size:11px; color:var(--text-sub);">タップで即作成＆タイマー始動</span>
      </div>
      <div class="quick-cats">
        <button class="quick-cat-btn" onclick="quickCategoryStart('📚 集中勉強', 25)"><span>📚</span><span>勉強 25分</span></button>
        <button class="quick-cat-btn" onclick="quickCategoryStart('💪 筋トレ・運動', 15)"><span>💪</span><span>運動 15分</span></button>
        <button class="quick-cat-btn" onclick="quickCategoryStart('🧹 部屋・机の片付け', 10)"><span>🧹</span><span>片付け 10分</span></button>
        <button class="quick-cat-btn" onclick="quickCategoryStart('🔥 ガチ作業タイム', 45)"><span>🔥</span><span>ガチ 45分</span></button>
      </div>

      <div style="font-size:11px; font-weight:bold; color:var(--text-sub); margin-bottom:4px;">🕒 よくやるタスク履歴（タップで再挑戦）</div>
      <div class="history-chips" id="task-history-chips"></div>
    </div>

    <div class="card">
      <div class="card-title">
        <span>📋 未達成クエスト一覧</span>
        <span id="pending-count-badge" style="font-size:12px; color:var(--primary);">0件</span>
      </div>
      <div style="font-size:11px; color:var(--text-sub); margin-bottom:8px;">
        ⏱️ 「▶ 集中」でビジュアルタイマーを動かし、すべてのブロックが消える（目標時間経過）と達成できます！
      </div>
      <div id="quest-list-home"></div>
    </div>
  </div>

  <!-- TAB 2: クエスト -->
  <div id="tab-quests" class="tab-view">
    <div class="card">
      <div class="card-title">
        <span>📝 新規クエスト＆継続スケジュール作成</span>
      </div>
      <div style="display:grid; gap:8px;">
        <div style="display:flex; gap:6px;">
          <input type="text" id="quest-title-input" placeholder="クエスト名 (例: 英単語50個、ランニング)">
          <select id="quest-min-input" style="width:130px;" onchange="onQuestMinSelectChange()">
            <option value="1">1分(試)</option>
            <option value="3">3分</option>
            <option value="5">5分</option>
            <option value="10">10分</option>
            <option value="15">15分</option>
            <option value="25" selected>25分</option>
            <option value="45">45分</option>
            <option value="60">60分(1h)</option>
            <option value="90">90分(1.5h)</option>
            <option value="120">120分(2h)</option>
            <option value="custom">自由入力...</option>
          </select>
        </div>
        <div id="quest-custom-min-row" style="display:none; align-items:center; gap:8px;">
          <label style="font-size:12px; font-weight:bold; white-space:nowrap;">⏱️ 目標分数 (1〜360分):</label>
          <input type="number" id="quest-custom-min-val" min="1" max="360" value="20" oninput="updateQuestRewardPreview()" style="padding:8px;">
        </div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:6px;">
          <div>
            <label style="font-size:11px; font-weight:bold; color:var(--text-sub);">📅 実施期間</label>
            <select id="quest-period-input" style="font-size:12px; padding:8px;" onchange="toggleCustomDaysInput()">
              <option value="1">1回のみ（単発）</option>
              <option value="7">1週間（7日間）</option>
              <option value="14">2週間（14日間）</option>
              <option value="30">1ヶ月（30日間）</option>
              <option value="custom">カスタム日数指定...</option>
            </select>
          </div>
          <div>
            <label style="font-size:11px; font-weight:bold; color:var(--text-sub);">🔁 実施ペース（何日おき）</label>
            <select id="quest-interval-input" style="font-size:12px; padding:8px;" onchange="toggleCustomIntervalInput()">
              <option value="1">毎日（1日ごと）</option>
              <option value="2">1日おき（2日ごと）</option>
              <option value="3">2日おき（3日ごと）</option>
              <option value="7">毎週（7日ごと）</option>
              <option value="custom">カスタム間隔指定...</option>
            </select>
          </div>
        </div>
        <div id="quest-custom-sched-row" style="display:none; grid-template-columns:1fr 1fr; gap:6px;">
          <input type="number" id="quest-custom-days" min="1" max="365" value="10" placeholder="期間(日数)" style="font-size:12px; padding:8px;">
          <input type="number" id="quest-custom-interval" min="1" max="60" value="2" placeholder="何日ごと(例:2)" style="font-size:12px; padding:8px;">
        </div>
        <div class="reward-preview-box" id="quest-reward-preview">
          🎁 達成報酬予定: 🪙+60 / EXP+90 / 🧪幻の薬×1 + 🥔ポテチ×1
        </div>
        <button style="background:var(--primary); color:#fff; padding:12px; font-size:14px;" onclick="addCustomQuest()">＋ クエストを登録する</button>
      </div>
    </div>

    <div class="card">
      <div class="card-title"><span>📋 登録中のクエスト管理</span></div>
      <div id="quest-list-tab"></div>
    </div>
  </div>

  <!-- TAB 3: ショップ -->
  <div id="tab-shop" class="tab-view">
    <div class="card">
      <div class="card-title">
        <span>👑 相棒の装着アイテムショップ</span>
        <span style="font-size:11px; color:var(--text-sub);">相棒をカッコよくドレスアップ！</span>
      </div>
      <div id="shop-acc-list" style="display:grid; gap:8px;"></div>
    </div>

    <div class="card">
      <div class="card-title">
        <span>🌌 豪華アニメーション背景ショップ</span>
        <span style="font-size:11px; color:var(--text-sub);">購入後すぐ着せ替え可能</span>
      </div>
      <div id="shop-bg-list" style="display:grid; gap:8px;"></div>
    </div>

    <div class="card">
      <div class="card-title">
        <span>🎟️ 自分へのごほうびサービス券</span>
        <span style="font-size:11px; color:var(--text-sub);">現実の休憩・楽しみを解禁！</span>
      </div>
      <div style="display:grid; gap:8px;">
        <div class="quest-item">
          <div>
            <div style="font-weight:bold;">🍫 好きなお菓子を食べれる券</div>
            <div style="font-size:12px; color:var(--text-sub);">頑張った自分にお気に入りのおやつを許可！</div>
          </div>
          <button style="background:#ec4899; color:#fff; padding:8px 12px;" onclick="buyVoucher('snack', '🍫 好きなお菓子を食べれる券', 80)">🪙 80</button>
        </div>
        <div class="quest-item">
          <div>
            <div style="font-weight:bold;">📱 スマホ・動画30分見放題券</div>
            <div style="font-size:12px; color:var(--text-sub);">罪悪感ゼロで動画やSNSを楽しめる券</div>
          </div>
          <button style="background:#ec4899; color:#fff; padding:8px 12px;" onclick="buyVoucher('video30', '📱 スマホ・動画30分見放題券', 120)">🪙 120</button>
        </div>
        <div class="quest-item">
          <div>
            <div style="font-weight:bold;">🎮 ゲーム1時間フリーパス券</div>
            <div style="font-size:12px; color:var(--text-sub);">思いっきりゲームで遊んでリフレッシュ！</div>
          </div>
          <button style="background:#ec4899; color:#fff; padding:8px 12px;" onclick="buyVoucher('game60', '🎮 ゲーム1時間フリーパス券', 200)">🪙 200</button>
        </div>
        <div style="display:flex; gap:6px; margin-top:4px;">
          <input type="text" id="custom-voucher-name" placeholder="オリジナルサービス券名 (例: ラーメン解禁券)">
          <button style="background:#8b5cf6; color:#fff; padding:0 12px; white-space:nowrap; font-size:12px;" onclick="buyCustomVoucher()">🪙150で作成</button>
        </div>
      </div>

      <div style="font-size:12px; font-weight:bold; margin:14px 0 6px; color:#b45309;">🎒 所持中のサービス券（タップで使用）</div>
      <div id="voucher-inventory-list"></div>
    </div>

    <div class="card">
      <div class="card-title">🛒 育成アイテムショップ</div>
      <div style="display:grid; gap:8px;">
        <div class="quest-item">
          <div>
            <div style="font-weight:bold;">🥔 サクサクポテチ (+30 EXP)</div>
            <div style="font-size:12px; color:var(--text-sub);">手軽なおやつで相棒が喜ぶ</div>
          </div>
          <button style="background:#f59e0b; color:#fff; padding:8px 14px;" onclick="buyItem('potechi', 30)">🪙 30</button>
        </div>
        <div class="quest-item">
          <div>
            <div style="font-weight:bold;">🧪 幻の薬 (+120 EXP)</div>
            <div style="font-size:12px; color:var(--text-sub);">一気にレベルアップの秘薬</div>
          </div>
          <button style="background:#f59e0b; color:#fff; padding:8px 14px;" onclick="buyItem('elixir', 100)">🪙 100</button>
        </div>
        <div class="quest-item">
          <div>
            <div style="font-weight:bold;">🎮 最新ゲーム機 Switch５ (+350 EXP)</div>
            <div style="font-size:12px; color:var(--text-sub);">相棒のテンション最高潮！</div>
          </div>
          <button style="background:#f59e0b; color:#fff; padding:8px 14px;" onclick="buyItem('switch5', 250)">🪙 250</button>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="card-title">🎁 友達招待＆特典コード</div>
      <div style="background:#f3f4f6; padding:10px; border-radius:10px; font-size:13px; margin-bottom:10px;">
        あなたの招待コード: <strong id="my-invite-code" style="color:var(--primary); font-size:15px;">QP-0000</strong>
        <button style="background:#e5e7eb; padding:4px 8px; font-size:11px; margin-left:6px;" onclick="copyInviteCode()">コピー</button>
      </div>
      <div style="display:flex; gap:6px;">
        <input type="text" id="promo-code-input" placeholder="コードを入力 (友達コード or DEV777)">
        <button style="background:var(--primary); color:#fff; padding:0 16px; white-space:nowrap;" onclick="redeemCode()">適用</button>
      </div>
    </div>
  </div>

  <!-- TAB 4: フレンド -->
  <div id="tab-friends" class="tab-view">
    <div class="card">
      <div class="card-title">👥 フレンド・応援（エール）</div>
      <div style="font-size:13px; color:var(--text-sub); margin-bottom:12px; line-height:1.5;">
        フレンドに「🔥 エール」を送ってお互いにコイン＆EXPボーナスを獲得しよう！
      </div>
      <div style="display:flex; gap:6px; margin-bottom:14px;">
        <input type="text" id="friend-id-input" placeholder="フレンドIDを入力 (例: QP-5821)">
        <button style="background:var(--primary); color:#fff; padding:0 16px; white-space:nowrap;" onclick="addFriend()">＋ 登録</button>
      </div>
      <div style="font-size:13px; font-weight:bold; margin-bottom:8px;">🤝 登録済みフレンド一覧</div>
      <div id="friend-list-box"></div>
    </div>

    <div class="card">
      <div class="card-title">🏆 ライバルランキング</div>
      <div style="font-size:12px; color:var(--text-sub); margin-bottom:10px;">累計集中時間と相棒レベルのランキング！</div>
      <div id="ranking-list-box"></div>
    </div>
  </div>

  <!-- TAB 5: 図鑑＆記録 -->
  <div id="tab-zukan" class="tab-view">
    <div class="card">
      <div class="card-title">
        <span>🏆 トロフィー・称号図鑑＆記録</span>
        <span id="trophy-count-badge" style="font-size:12px; color:var(--primary);">0 / 18</span>
      </div>

      <div class="sub-tabs">
        <button class="sub-tab-btn active" onclick="switchZukanSubTab('trophies', this)">🏅 称号・トロフィー</button>
        <button class="sub-tab-btn" onclick="switchZukanSubTab('evolution', this)">📖 進化図鑑</button>
        <button class="sub-tab-btn" onclick="switchZukanSubTab('stats', this)">📊 集中データ</button>
      </div>

      <div id="zukan-sub-trophies">
        <div style="background:#eef2ff; border:1px solid #c7d2fe; border-radius:10px; padding:10px; font-size:12px; margin-bottom:10px;">
          🎖️ 装備中の称号: <strong id="zukan-active-title" style="color:var(--primary);">駆け出しの冒険者</strong><br>
          <span style="color:var(--text-sub); font-size:11px;">獲得した称号をタップして装備すると、プロフィールやランキングに表示されます！</span>
        </div>
        <div class="grid-2col" id="trophy-grid"></div>
      </div>

      <div id="zukan-sub-evolution" style="display:none;">
        <div style="font-size:12px; color:var(--text-sub); margin-bottom:10px;">
          これまでに到達した進化形態や各ルートの姿を確認できます！
        </div>
        <div id="evolution-dex-list"></div>
      </div>

      <div id="zukan-sub-stats" style="display:none;">
        <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px; text-align:center; margin-bottom:14px;">
          <div style="background:#eef2ff; padding:10px; border-radius:12px;">
            <div style="font-size:11px; color:var(--text-sub);">累計集中時間</div>
            <div style="font-size:17px; font-weight:900; color:var(--primary);" id="stat-total-min">0分</div>
          </div>
          <div style="background:#ecfdf5; padding:10px; border-radius:12px;">
            <div style="font-size:11px; color:var(--text-sub);">達成クエスト</div>
            <div style="font-size:17px; font-weight:900; color:var(--success);" id="stat-total-quests">0件</div>
          </div>
          <div style="background:#fffbeb; padding:10px; border-radius:12px;">
            <div style="font-size:11px; color:var(--text-sub);">最高連続ログイン</div>
            <div style="font-size:15px; font-weight:900; color:var(--accent);" id="stat-streak-rec">1日</div>
          </div>
        </div>
        <div style="font-size:12px; font-weight:bold; margin-bottom:6px;">過去7日間の集中分数</div>
        <div class="chart-bars" id="weekly-chart"></div>
      </div>
    </div>
  </div>

  <!-- TAB 6: きせかえ＆設定 -->
  <div id="tab-custom" class="tab-view">
    <div class="card">
      <div class="card-title">
        <span>🖼️ アニメーション背景きせかえ</span>
        <span style="font-size:11px; color:var(--text-sub);">すべて動く背景！</span>
      </div>
      <div class="grid-2col" id="bg-wardrobe-grid"></div>
    </div>

    <div class="card">
      <div class="card-title">
        <span>👑 相棒の装着アイテム（複数装備OK）</span>
        <span style="font-size:11px; color:var(--text-sub);">ショップで購入して装備！</span>
      </div>
      <div class="grid-2col" id="acc-wardrobe-grid"></div>
    </div>

    <div class="card">
      <div class="card-title">🔄 育成ルートの切り替え</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
        <button style="background:#fee2e2; color:#991b1b; padding:12px;" onclick="switchRoute('dragon')">🐉 紅蓮ドラゴン</button>
        <button style="background:#fce7f3; color:#9d174d; padding:12px;" onclick="switchRoute('spirit')">🐱 もふもふ精霊</button>
        <button style="background:#e0f2fe; color:#075985; padding:12px;" onclick="switchRoute('mecha')">🤖 メカロボルート</button>
        <button style="background:#d1fae5; color:#065f46; padding:12px;" onclick="switchRoute('custom')">🎨 オリジナルキャラ</button>
      </div>
    </div>

    <div class="card">
      <div class="card-title">🎨 オリジナルキャラクター詳細設定</div>
      <div style="display:grid; gap:10px;">
        <div>
          <label style="font-size:12px; font-weight:bold;">種族・ルート名</label>
          <input type="text" id="cust-route-name" placeholder="例: フェニックス育成ルート">
        </div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
          <div>
            <label style="font-size:12px; font-weight:bold;">シンボル絵文字</label>
            <input type="text" id="cust-emoji" placeholder="例: 🦊" maxlength="4">
          </div>
          <div>
            <label style="font-size:12px; font-weight:bold;">テーマカラー</label>
            <input type="color" id="cust-color" value="#10b981" style="height:42px; padding:4px;">
          </div>
        </div>
        <div>
          <label style="font-size:12px; font-weight:bold;">第1形態の名前 (Lv.1〜)</label>
          <input type="text" id="cust-s1" placeholder="例: チビキツネ">
        </div>
        <div>
          <label style="font-size:12px; font-weight:bold;">第2形態の名前 (Lv.5〜)</label>
          <input type="text" id="cust-s2" placeholder="例: 炎尾の狐">
        </div>
        <div>
          <label style="font-size:12px; font-weight:bold;">第3形態の名前 (Lv.12〜)</label>
          <input type="text" id="cust-s3" placeholder="例: 天狐の守護者">
        </div>
        <div>
          <label style="font-size:12px; font-weight:bold;">第4形態（最終進化）の名前 (Lv.22〜)</label>
          <input type="text" id="cust-s4" placeholder="例: 創世の九尾神">
        </div>
        <div>
          <label style="font-size:12px; font-weight:bold;">応援セリフ（カンマ区切り）</label>
          <input type="text" id="cust-quotes" placeholder="例: 燃えてきたぜ！,限界を超えろ！">
        </div>
        <div>
          <label style="font-size:12px; font-weight:bold;">オリジナルイラスト画像アップロード（任意）</label>
          <input type="file" id="cust-img-file" accept="image/*" onchange="handleCustomImageUpload(event)">
          <div id="cust-img-preview" style="margin-top:8px; text-align:center;"></div>
        </div>
        <div style="display:flex; gap:8px;">
          <button style="flex:1; background:var(--success); color:#fff; padding:12px;" onclick="saveCustomCharacter(true)">保存してオリキャラに切替</button>
          <button style="background:#ef4444; color:#fff; padding:12px;" onclick="clearCustomImage()">画像削除</button>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="card-title">⚙️ サウンド・通知・アカウント管理</div>
      <div style="display:grid; gap:10px;">
        <div class="quest-item">
          <div>
            <div style="font-weight:bold;">📅 連続ログインボーナス確認</div>
            <div style="font-size:12px; color:var(--text-sub);">現在の連続記録: <strong id="set-streak-info">1日</strong></div>
          </div>
          <button style="background:#f59e0b; color:#fff; padding:8px 14px;" onclick="openLoginBonusModal(true)">確認</button>
        </div>
        <div class="quest-item">
          <div>
            <div style="font-weight:bold;">🎵 BGM（集中ループ音楽）</div>
            <div style="font-size:12px; color:var(--text-sub);">タイマー作動中にリズムBGMを再生</div>
          </div>
          <button id="set-bgm-btn" style="background:var(--success); color:#fff; padding:8px 16px;" onclick="toggleAudioSetting('bgm')">ON</button>
        </div>
        <div class="quest-item">
          <div>
            <div style="font-weight:bold;">🔊 効果音（SE・レベルアップ音）</div>
            <div style="font-size:12px; color:var(--text-sub);">ボタン操作や達成時のファンファーレ</div>
          </div>
          <button id="set-se-btn" style="background:var(--success); color:#fff; padding:8px 16px;" onclick="toggleAudioSetting('se')">ON</button>
        </div>
        <div class="quest-item">
          <div>
            <div style="font-weight:bold;">🔔 未達成タスクのリマインド通知</div>
            <div style="font-size:12px; color:var(--text-sub);">タスクが残っていると定期的に通知</div>
          </div>
          <button style="background:var(--primary); color:#fff; padding:8px 14px;" onclick="requestBrowserNotification()">許可設定</button>
        </div>
        <div style="display:flex; gap:8px; margin-top:4px;">
          <button style="flex:1; background:#4f46e5; color:#fff; padding:10px;" onclick="returnToTitle()">プレイヤー選択画面へ</button>
          <button style="background:#ef4444; color:#fff; padding:10px 14px;" onclick="openDeleteAccountModal(currentUserId)">このアカウントを削除</button>
        </div>
      </div>
    </div>
  </div>

</div>

<!-- 連続ログインボーナスモーダル -->
<div class="modal-backdrop" id="login-bonus-modal">
  <div class="modal-box" style="text-align:center;">
    <div style="font-size:28px; margin-bottom:4px;">🎁</div>
    <h3 style="margin:0 0 4px; color:#b45309;">連続ログインボーナス！</h3>
    <div id="login-streak-subtitle" style="font-size:13px; font-weight:bold; color:#dc2626; margin-bottom:8px;">
      🔥 連続 1日目！毎日ログインで豪華報酬！
    </div>
    <div class="login-grid" id="login-bonus-grid"></div>
    <div id="login-bonus-reward-text" style="background:#fffbeb; border:1px solid #fde68a; border-radius:10px; padding:10px; font-size:13px; font-weight:bold; color:#92400e; margin-bottom:12px;">
      本日のボーナス: 🪙 +50 コイン
    </div>
    <button id="btn-claim-login" style="width:100%; background:linear-gradient(90deg, #f59e0b, #ea580c); color:#fff; padding:12px; font-size:15px;" onclick="claimDailyLoginBonus()">🎁 ボーナスを受け取る！</button>
  </div>
</div>

<!-- アカウント削除確認モーダル -->
<div class="modal-backdrop" id="delete-modal">
  <div class="modal-box">
    <h3 style="margin-top:0; color:#dc2626;">🗑️ アカウント削除の確認</h3>
    <p id="delete-modal-text" style="font-size:14px; line-height:1.6;">
      このプレイヤーのデータを完全に削除しますか？この操作は取り消せません。
    </p>
    <div style="display:flex; gap:10px; justify-content:flex-end; margin-top:16px;">
      <button style="background:#e5e7eb; color:#374151; padding:10px 16px;" onclick="closeDeleteModal()">キャンセル</button>
      <button style="background:#dc2626; color:#fff; padding:10px 16px;" onclick="confirmDeleteAccount()">削除する</button>
    </div>
  </div>
</div>

<!-- ボトムナビゲーション（6タブ） -->
<nav class="bottom-nav">
  <button class="nav-btn active" onclick="switchTab('home', this)"><span class="nav-icon">🏠</span><span>ホーム</span></button>
  <button class="nav-btn" onclick="switchTab('quests', this)"><span class="nav-icon">📝</span><span>クエスト</span></button>
  <button class="nav-btn" onclick="switchTab('shop', this)"><span class="nav-icon">🛒</span><span>ショップ</span></button>
  <button class="nav-btn" onclick="switchTab('friends', this)"><span class="nav-icon">👥</span><span>フレンド</span></button>
  <button class="nav-btn" onclick="switchTab('zukan', this)"><span class="nav-icon">🏆</span><span>図鑑</span></button>
  <button class="nav-btn" onclick="switchTab('custom', this)"><span class="nav-icon">🎨</span><span>設定</span></button>
</nav>

<script>
/* =========================================================
   1. マスターデータ（背景・装備・ルート・ログイン・称号トロフィー）
========================================================= */
const BG_THEMES = {
  forest:    { id: 'forest',    name: '🌿 生い茂る森林',       price: 0,   desc: '生い茂る濃緑の樹冠・太い木の幹・揺れるシダ植物と木漏れ日' },
  ocean:     { id: 'ocean',     name: '🌊 深海の光芒',         price: 0,   desc: '海面から差し込む光の筋・立ち昇る気泡・泳ぐウミガメ' },
  sakura:    { id: 'sakura',    name: '🌸 満開の桜並木',       price: 0,   desc: '青空と桜のアーチの下で舞い散る無数の桜の花びら' },
  sunset:    { id: 'sunset',    name: '🌅 夕焼けスカイライン', price: 0,   desc: '茜色の空に流れる雲と輝く夕日のハロー' },
  galaxy:    { id: 'galaxy',    name: '🌌 銀河ネビュラ空間',   price: 300, desc: '【豪華】回転する星雲と流れ星が駆け抜ける深宇宙' },
  skycastle: { id: 'skycastle', name: '🏯 黄金の天空城',       price: 500, desc: '【超豪華】黄金の光柱・回転魔法陣・舞い昇る金色の光粒' },
  crimson:   { id: 'crimson',   name: '🐉 紅蓮の龍神殿',       price: 800, desc: '【最高峰】灼熱の炎の照り返しと激しく舞う紅蓮の火の粉' }
};

const ACCESSORIES = {
  crown:   { id: 'crown',   name: '👑 覇王の黄金クラウン',   price: 180, desc: '頭上に輝く王者の豪華な王冠' },
  shades:  { id: 'shades',  name: '🕶️ 伝説のグラサン',       price: 150, desc: 'クールに決まる特製サングラス！' },
  wings:   { id: 'wings',   name: '👼 天使の聖なる翼',       price: 350, desc: '神々しく羽ばたく純白の翼' },
  aura:    { id: 'aura',    name: '🔥 覚醒の超サイヤオーラ', price: 450, desc: '黄金のオーラが立ち昇る特別エフェクト！' },
  sword:   { id: 'sword',   name: '⚔️ 竜殺しの大剣',         price: 400, desc: '勇者の証である伝説の聖剣' }
};

const ROUTES = {
  dragon: {
    name: '紅蓮ドラゴンルート',
    emoji: '🐉',
    color: '#dc2626',
    stages: ['紅蓮のベビードラゴン', 'ブレイズドレイク', 'スカイワイバーン', '創世の紅蓮神龍王'],
    stageDesc: [
      '生まれたばかりの炎竜の幼体。小さな体から熱い闘志を燃やす。',
      '翼が発達し、口から灼熱の火炎ブレスを放てるようになった成長期。',
      '大空を自在に舞い、強靭な爪と翼で邪悪を討ち払う飛竜戦士。',
      '神話に語られる究極の龍神王。黄金の冠と聖なる翼を纏う絶対王者。'
    ],
    quotes: [
      '「今日も灼熱の集中力で突き進もうぜ！」',
      '「胸の炎が燃え上がってきた！タスクを焼き尽くそう！」',
      '「大空を支配する翼で、どんな目標も飛び越える！」',
      '「創世の神龍王の力で、限界の向こう側へ到達しよう！」'
    ]
  },
  spirit: {
    name: 'もふもふ精霊ルート',
    emoji: '🐱',
    color: '#db2777',
    stages: ['ひだまり子ネコ', 'スターキャット', '九尾の月光精霊', '銀河の守護神獣'],
    stageDesc: [
      '日向ぼっこが大好きな精霊の赤ちゃん。飼い主の努力が大好き。',
      '頭上に光の輪を宿し、星屑の魔力を操るようになった精霊猫。',
      '複数の尻尾に月光の魔力を宿し、持ち主の集中力を極限まで高める。',
      '銀河の星々を守護する伝説の神獣。神々しい輝きで全てを照らす。'
    ],
    quotes: [
      '「にゃ〜ん！いっしょにコツコツがんばろうね！」',
      '「星のかけらを集めるみたいにタスクを片付けよう！」',
      '「月光の魔力で集中力がぐんぐん高まるよ！」',
      '「銀河の彼方まで、キミの努力を応援してるにゃ！」'
    ]
  },
  mecha: {
    name: 'メカロボルート',
    emoji: '🤖',
    color: '#0284c7',
    stages: ['おそうじミニロボ', 'ジェットサイバー', 'アルティメットナイト', '超次元コスモ機神'],
    stageDesc: [
      '学習と作業のサポート用に開発された小型自律ロボット。',
      '高出力ブースターを搭載し、高速タスク処理が可能になった改良機。',
      'エネルギーウイングと聖剣を装備したサイバー騎士。',
      '超次元コアを搭載した究極の守護機神。あらゆる困難を突破する。'
    ],
    quotes: [
      '「ピピッ！集中モード起動、タスクをスキャンします！」',
      '「エネルギー充填完了！高速処理でクリアしよう！」',
      '「全システム絶好調！キミの集中力は最強クラスだ！」',
      '「超次元エンジン全開！不可能を可能にするぞ！」'
    ]
  }
};

const LOGIN_REWARDS = [
  { day: 1, label: '🪙 50',       type: 'coins',   val: 50,  desc: '🪙 +50 コイン' },
  { day: 2, label: '🥔 ポテチ×2', type: 'potechi', val: 2,   desc: '🥔 サクサクポテチ × 2' },
  { day: 3, label: '🪙 120',      type: 'coins',   val: 120, desc: '🪙 +120 コイン' },
  { day: 4, label: '🧪 幻の薬×1', type: 'elixir',  val: 1,   desc: '🧪 幻の薬 × 1' },
  { day: 5, label: '🪙 250',      type: 'coins',   val: 250, desc: '🪙 +250 コイン' },
  { day: 6, label: '🧪 幻の薬×2', type: 'elixir',  val: 2,   desc: '🧪 幻の薬 × 2' },
  { day: 7, label: '🎮 Switch5!', type: 'switch5', val: 1,   desc: '🎮 Switch５ × 1 ＋ 🪙 +500 コイン！' }
];

const TROPHIES = [
  { id: 't_start',    icon: '🌱', title: '駆け出しの冒険者',     desc: '育成を開始した証',               check: u => true },
  { id: 't_min15',    icon: '⏱️', title: '集中ビギナー',         desc: '累計集中時間 15分達成',          check: u => (u.totalMinutes || 0) >= 15 },
  { id: 't_min60',    icon: '🔥', title: '1時間の壁突破者',      desc: '累計集中時間 60分達成',          check: u => (u.totalMinutes || 0) >= 60 },
  { id: 't_min300',   icon: '⚡', title: '集中の達人',           desc: '累計集中時間 300分(5h)達成',     check: u => (u.totalMinutes || 0) >= 300 },
  { id: 't_min600',   icon: '💎', title: '鉄人の集中力',         desc: '累計集中時間 600分(10h)達成',    check: u => (u.totalMinutes || 0) >= 600 },
  { id: 't_min1500',  icon: '🌌', title: '時を超える賢者',       desc: '累計集中時間 1500分(25h)達成',   check: u => (u.totalMinutes || 0) >= 1500 },
  { id: 't_min3000',  icon: '👑', title: '伝説のグランドマスター', desc: '累計集中時間 3000分(50h)達成',  check: u => (u.totalMinutes || 0) >= 3000 },
  { id: 't_q5',       icon: '📝', title: 'タスクハンター',       desc: 'クエストを累計 5件達成',         check: u => (u.totalQuests || 0) >= 5 },
  { id: 't_q25',      icon: '🗡️', title: 'クエストマスター',     desc: 'クエストを累計 25件達成',        check: u => (u.totalQuests || 0) >= 25 },
  { id: 't_q100',     icon: '🏅', title: '百戦錬磨の英雄',       desc: 'クエストを累計 100件達成',       check: u => (u.totalQuests || 0) >= 100 },
  { id: 't_evo2',     icon: '✨', title: '目覚めし力',           desc: '相棒がLv.5(第2形態)に進化',      check: u => u.lv >= 5 },
  { id: 't_evo3',     icon: '🪽', title: '天空の覇者',           desc: '相棒がLv.12(第3形態)に進化',     check: u => u.lv >= 12 },
  { id: 't_evo4',     icon: '🌟', title: '創世の神話',           desc: '相棒がLv.22(最終形態)に進化',    check: u => u.lv >= 22 },
  { id: 't_acc1',     icon: '🎀', title: 'おしゃれデビュー',     desc: '相棒の装着アイテムを入手',       check: u => (u.unlockedAccs || []).length >= 1 },
  { id: 't_bg1',      icon: '🖼️', title: '空間クリエイター',     desc: 'ショップで新しい背景を解放',     check: u => (u.unlockedBgs || []).length >= 5 },
  { id: 't_coin1000', icon: '💰', title: '大富豪チャレンジャー', desc: '所持コイン 1000枚突破',          check: u => (u.coins || 0) >= 1000 },
  { id: 't_streak3',  icon: '📅', title: '不屈のチャレンジャー', desc: '連続ログイン 3日達成',           check: u => (u.maxStreak || u.loginStreak || 1) >= 3 },
  { id: 't_streak7',  icon: '🏆', title: '1週間の継続王',        desc: '連続ログイン 7日達成',           check: u => (u.maxStreak || u.loginStreak || 1) >= 7 }
];

/* =========================================================
   2. ビジュアルタイマー（60セグメント液晶＋白色ダイヤル筐体）
========================================================= */
const VT_THEMES = {
  red:   { main: '#dc2626', bright: '#ef4444', dark: '#270a0a', dial: '#dc2626', dialDark: '#991b1b' },
  blue:  { main: '#0284c7', bright: '#38bdf8', dark: '#081b29', dial: '#0284c7', dialDark: '#075985' },
  green: { main: '#059669', bright: '#10b981', dark: '#052218', dial: '#059669', dialDark: '#065f46' }
};
let vtColorKey = 'red';

function initVisualTimerSVG() {
  const svg = document.getElementById('visual-timer-svg');
  if (!svg) return;

  const cx = 150, cy = 150;
  let ticksHtml = '';
  for (let i = 0; i < 60; i++) {
    const angleDeg = i * 6 - 90;
    const rad = angleDeg * Math.PI / 180;
    const isMajor = (i % 5 === 0);
    const r1 = isMajor ? 108 : 112;
    const r2 = 120;
    const x1 = (cx + r1 * Math.cos(rad)).toFixed(2);
    const y1 = (cy + r1 * Math.sin(rad)).toFixed(2);
    const x2 = (cx + r2 * Math.cos(rad)).toFixed(2);
    const y2 = (cy + r2 * Math.sin(rad)).toFixed(2);
    ticksHtml += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#6b7280" stroke-width="${isMajor ? 2.2 : 1.1}" stroke-linecap="round"/>`;

    if (isMajor) {
      const rNum = 132;
      const nx = (cx + rNum * Math.cos(rad)).toFixed(2);
      const ny = (cy + rNum * Math.sin(rad)).toFixed(2);
      ticksHtml += `<text x="${nx}" y="${ny}" text-anchor="middle" dominant-baseline="central" fill="#4b5563" font-size="13.5" font-weight="800" font-family="Arial, sans-serif">${i}</text>`;
    }
  }

  // 0 -> 5 の回転方向矢印
  ticksHtml += `
    <path d="M 161 18 Q 173 20 183 25" fill="none" stroke="#6b7280" stroke-width="1.3" stroke-linecap="round"/>
    <polygon points="185,26 179,21 181,27" fill="#6b7280"/>
  `;

  // 60分割セグメント（台形ブロック）生成
  let segsHtml = '';
  const rIn = 62, rOut = 97;
  for (let i = 0; i < 60; i++) {
    const a1 = (i * 6 + 0.85 - 90) * Math.PI / 180;
    const a2 = ((i + 1) * 6 - 0.85 - 90) * Math.PI / 180;

    const x1In  = (cx + rIn * Math.cos(a1)).toFixed(2);
    const y1In  = (cy + rIn * Math.sin(a1)).toFixed(2);
    const x1Out = (cx + rOut * Math.cos(a1)).toFixed(2);
    const y1Out = (cy + rOut * Math.sin(a1)).toFixed(2);
    const x2Out = (cx + rOut * Math.cos(a2)).toFixed(2);
    const y2Out = (cy + rOut * Math.sin(a2)).toFixed(2);
    const x2In  = (cx + rIn * Math.cos(a2)).toFixed(2);
    const y2In  = (cy + rIn * Math.sin(a2)).toFixed(2);

    const d = `M ${x1In} ${y1In} L ${x1Out} ${y1Out} A ${rOut} ${rOut} 0 0 1 ${x2Out} ${y2Out} L ${x2In} ${y2In} A ${rIn} ${rIn} 0 0 0 ${x1In} ${y1In} Z`;
    segsHtml += `<path id="vt-seg-${i}" d="${d}" fill="#220808"/>`;
  }

  // 右上の赤い回転ダイヤル（ギザギザ歯車風）
  let dialTeeth = '';
  for (let k = 0; k < 14; k++) {
    const ty = 46 + k * 4.5;
    const tx = 285 + Math.sin((k / 13) * Math.PI) * 5;
    dialTeeth += `<rect x="${tx - 6}" y="${ty}" width="11" height="2.4" rx="1" fill="#7f1d1d" transform="rotate(24 ${tx} ${ty})"/>`;
  }

  svg.innerHTML = `
    <defs>
      <linearGradient id="vtBodyGrad" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#ffffff"/>
        <stop offset="65%" stop-color="#f1f5f9"/>
        <stop offset="100%" stop-color="#cbd5e1"/>
      </linearGradient>
      <radialGradient id="vtLcdGrad" cx="50%" cy="45%" r="55%">
        <stop offset="0%" stop-color="#18181b"/>
        <stop offset="100%" stop-color="#050507"/>
      </radialGradient>
    </defs>

    <!-- 右上の赤い調整ダイヤル -->
    <g id="vt-side-dial" style="cursor:pointer;">
      <path d="M 268 38 C 292 52 300 84 290 112 L 274 106 C 282 84 275 58 256 46 Z" fill="#dc2626" stroke="#7f1d1d" stroke-width="1.5"/>
      ${dialTeeth}
    </g>

    <!-- 白い角丸スクエア筐体 -->
    <rect x="8" y="8" width="284" height="284" rx="64" fill="url(#vtBodyGrad)" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="13" y="13" width="274" height="274" rx="60" fill="none" stroke="rgba(255,255,255,0.85)" stroke-width="2"/>

    <!-- 外周の60目盛り＆0〜55数字 -->
    ${ticksHtml}

    <!-- 内側の黒い円形液晶ディスプレイ -->
    <circle cx="150" cy="150" r="103" fill="url(#vtLcdGrad)" stroke="#334155" stroke-width="2.5"/>

    <!-- 60分割セグメントブロック -->
    <g id="vt-segments-group">${segsHtml}</g>

    <!-- 中央コア液晶（黒円＋白リング） -->
    <circle cx="150" cy="150" r="57" fill="#09090b"/>
    <circle cx="150" cy="150" r="53.5" fill="none" stroke="rgba(255,255,255,0.82)" stroke-width="1.6"/>
    <!-- 真上0分の基準ギャップ -->
    <rect x="147.5" y="95" width="5" height="4" fill="#09090b"/>

    <!-- 上部6ドット逆三角形マーク -->
    <g fill="#f8fafc" opacity="0.9">
      <circle cx="143" cy="112" r="2.1"/>
      <circle cx="150" cy="112" r="2.1"/>
      <circle cx="157" cy="112" r="2.1"/>
      <circle cx="146.5" cy="117.5" r="2.1"/>
      <circle cx="153.5" cy="117.5" r="2.1"/>
      <circle cx="150" cy="123" r="2.1"/>
    </g>

    <!-- 60分超過時の周回バッジ -->
    <text id="vt-extra-badge" x="150" y="132" text-anchor="middle" fill="#fbbf24" font-size="9.5" font-weight="900" style="display:none;">+30m</text>

    <!-- 中央デジタルカウントダウン数字 -->
    <text id="vt-digits-text" x="148" y="154" text-anchor="middle" dominant-baseline="central" fill="#ffffff" font-size="31" font-weight="900" font-family="'Courier New', monospace" letter-spacing="-1">05:00</text>
    <text x="143" y="168" text-anchor="middle" fill="#d1d5db" font-size="8.5" font-weight="900">M</text>
    <text x="191" y="168" text-anchor="middle" fill="#d1d5db" font-size="8.5" font-weight="900">S</text>

    <!-- 下部スピーカーアイコン（タップでBGM切替） -->
    <g id="vt-speaker-btn" style="cursor:pointer;" transform="translate(150, 185)">
      <rect x="-24" y="-12" width="48" height="22" fill="transparent"/>
      <polygon points="-9,-3 -4,-3 1,-7 1,7 -4,3 -9,3" fill="#ffffff"/>
      <path id="vt-speaker-waves" d="M 4,-4 Q 8,0 4,4 M 7,-7 Q 13,0 7,7" fill="none" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>
      <line id="vt-speaker-mute" x1="4" y1="-4" x2="11" y2="4" stroke="#ef4444" stroke-width="2" style="display:none;"/>
    </g>
  `;

  setupVisualTimerInteractions();
  updateVisualTimerRender();
}

function setVisualTimerColor(key, btnEl) {
  if (!VT_THEMES[key]) return;
  vtColorKey = key;
  document.querySelectorAll('.vt-dot').forEach(d => d.classList.remove('active'));
  if (btnEl) btnEl.classList.add('active');
  playSE('click');
  updateVisualTimerRender();
}

function setupVisualTimerInteractions() {
  const svg = document.getElementById('visual-timer-svg');
  if (!svg) return;

  let isDraggingDial = false;

  function handleDialAngleFromEvent(clientX, clientY) {
    const u = getCurrentUser();
    if (activeQuestId && u && u.quests.some(q => q.id === activeQuestId)) {
      showToast('🔒 クエスト挑戦中は目標時間を変更できません（フリー時はダイヤル調整可）');
      return;
    }
    if (timerInterval) return;

    const rect = svg.getBoundingClientRect();
    const cx = rect.left + rect.width / 2;
    const cy = rect.top + rect.height / 2;
    const dx = clientX - cx;
    const dy = clientY - cy;
    const dist = Math.sqrt(dx * dx + dy * dy);
    const normR = dist / (rect.width / 2);

    // 中心コア(スピーカーボタン付近)以外をドラッグした場合に角度から分数をセット
    if (normR < 0.36) return;

    let deg = Math.atan2(dy, dx) * 180 / Math.PI + 90;
    if (deg < 0) deg += 360;
    let mins = Math.round(deg / 6);
    if (mins <= 0) mins = 60;
    if (mins > 60) mins = 60;

    timerTotalSeconds = mins * 60;
    timerSeconds = mins * 60;
    updateTimerDisplay();
  }

  svg.addEventListener('pointerdown', (e) => {
    if (e.target.closest('#vt-speaker-btn')) {
      toggleAudioSetting('bgm');
      updateVisualTimerRender();
      return;
    }
    if (e.target.closest('#vt-side-dial')) {
      const u = getCurrentUser();
      if (activeQuestId && u && u.quests.some(q => q.id === activeQuestId)) {
        showToast('🔒 クエスト挑戦中です！完了後にフリーダイヤルを使えます');
        return;
      }
      if (!timerInterval) {
        let curMin = Math.round(timerTotalSeconds / 60);
        curMin = (curMin >= 60) ? 5 : curMin + 5;
        timerTotalSeconds = curMin * 60;
        timerSeconds = curMin * 60;
        playSE('click');
        updateTimerDisplay();
      }
      return;
    }
    isDraggingDial = true;
    handleDialAngleFromEvent(e.clientX, e.clientY);
  });

  window.addEventListener('pointermove', (e) => {
    if (!isDraggingDial) return;
    handleDialAngleFromEvent(e.clientX, e.clientY);
  });

  window.addEventListener('pointerup', () => {
    if (isDraggingDial) {
      isDraggingDial = false;
      playSE('click');
    }
  });
}

function updateVisualTimerRender() {
  const theme = VT_THEMES[vtColorKey] || VT_THEMES.red;
  const s = Math.max(0, Math.ceil(timerSeconds));
  const m = Math.floor(s / 60);
  const rem = s % 60;

  const digitsEl = document.getElementById('vt-digits-text');
  if (digitsEl) {
    digitsEl.textContent = `${String(m).padStart(2, '0')}:${String(rem).padStart(2, '0')}`;
  }

  // 右上の側面のダイヤル色もテーマに合わせる
  const sideDialPath = document.querySelector('#vt-side-dial path');
  if (sideDialPath) sideDialPath.setAttribute('fill', theme.dial);

  // スピーカーアイコン状態
  const waves = document.getElementById('vt-speaker-waves');
  const mute = document.getElementById('vt-speaker-mute');
  if (waves && mute) {
    waves.style.display = audioSettings.bgm ? 'inline' : 'none';
    mute.style.display = audioSettings.bgm ? 'none' : 'inline';
  }

  // 60分超過バッジ
  const extraBadge = document.getElementById('vt-extra-badge');
  if (extraBadge) {
    if (s > 3600) {
      const overMin = Math.ceil((s - 3600) / 60);
      extraBadge.textContent = `+${overMin}分 (60分超)`;
      extraBadge.style.display = 'inline';
    } else {
      extraBadge.style.display = 'none';
    }
  }

  // 残り時間に応じた赤いセグメント点灯数（1目盛り＝1分、真上0から時計回り）
  const activeSegments = s <= 0 ? 0 : Math.min(60, Math.ceil(s / 60));
  // 現在の1分間の進捗（先端ブロックが秒ごとに少しずつ薄くなり、次の1分でパチッと消える）
  const secInCurrentMin = (s % 60 === 0 && s > 0) ? 60 : (s % 60);
  const tipRatio = s > 3600 ? 1 : Math.max(0.28, secInCurrentMin / 60);

  for (let i = 0; i < 60; i++) {
    const seg = document.getElementById(`vt-seg-${i}`);
    if (!seg) continue;
    if (i < activeSegments) {
      const isTip = (i === activeSegments - 1) && (s <= 3600) && !!timerInterval;
      seg.setAttribute('fill', isTip ? theme.bright : theme.main);
      seg.setAttribute('opacity', isTip ? tipRatio.toFixed(2) : '1');
    } else {
      seg.setAttribute('fill', theme.dark);
      seg.setAttribute('opacity', '0.72');
    }
  }
}

/* =========================================================
   3. HTML5 Canvas 全画面アニメーション背景エンジン
========================================================= */
let currentBgTheme = 'forest';
let bgParticles = [];
let bgAnimTime = 0;

function initBgCanvas() {
  const canvas = document.getElementById('bg-canvas');
  function resize() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  }
  window.addEventListener('resize', resize);
  resize();

  bgParticles = [];
  for (let i = 0; i < 75; i++) {
    bgParticles.push({
      x: Math.random(),
      y: Math.random(),
      r: Math.random() * 4 + 1.5,
      speedY: Math.random() * 0.002 + 0.0006,
      speedX: (Math.random() - 0.5) * 0.0012,
      phase: Math.random() * Math.PI * 2,
      rot: Math.random() * Math.PI * 2,
      rotSpeed: (Math.random() - 0.5) * 0.04
    });
  }

  function renderBgLoop() {
    bgAnimTime += 0.016;
    const canvasEl = document.getElementById('bg-canvas');
    if (!canvasEl) return;
    const ctx = canvasEl.getContext('2d');
    const w = canvasEl.width;
    const h = canvasEl.height;
    ctx.clearRect(0, 0, w, h);

    if (currentBgTheme === 'forest') {
      const grad = ctx.createLinearGradient(0, 0, 0, h);
      grad.addColorStop(0, '#064e3b');
      grad.addColorStop(0.5, '#047857');
      grad.addColorStop(1, '#022c22');
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, w, h);

      for (let i = 0; i < 5; i++) {
        const sx = w * (0.15 + i * 0.18) + Math.sin(bgAnimTime * 0.5 + i) * 30;
        const sGrad = ctx.createLinearGradient(sx, 0, sx + 70, h);
        sGrad.addColorStop(0, 'rgba(236, 253, 245, 0.28)');
        sGrad.addColorStop(1, 'rgba(236, 253, 245, 0)');
        ctx.fillStyle = sGrad;
        ctx.beginPath();
        ctx.moveTo(sx - 30, 0);
        ctx.lineTo(sx + 50, 0);
        ctx.lineTo(sx + 150, h);
        ctx.lineTo(sx - 70, h);
        ctx.closePath();
        ctx.fill();
      }

      ctx.fillStyle = '#064e3b';
      ctx.beginPath();
      ctx.moveTo(0, 0); ctx.lineTo(120, 0); ctx.lineTo(40, h); ctx.lineTo(0, h); ctx.closePath();
      ctx.fill();
      ctx.beginPath();
      ctx.moveTo(w, 0); ctx.lineTo(w - 140, 0); ctx.lineTo(w - 50, h); ctx.lineTo(w, h); ctx.closePath();
      ctx.fill();

      ctx.fillStyle = 'rgba(5, 150, 105, 0.85)';
      for (let i = 0; i < 14; i++) {
        const lx = (w / 12) * i;
        const sway = Math.sin(bgAnimTime * 1.6 + i) * 12;
        ctx.beginPath();
        ctx.ellipse(lx + sway, 20, 50, 24, 0.25, 0, Math.PI * 2);
        ctx.fill();
        ctx.beginPath();
        ctx.ellipse(lx - sway, h - 12, 58, 28, -0.2, 0, Math.PI * 2);
        ctx.fill();
      }

      bgParticles.forEach(p => {
        p.y -= p.speedY * 0.8;
        p.x += Math.sin(bgAnimTime + p.phase) * 0.001;
        if (p.y < -0.05) p.y = 1.05;
        const glow = 0.4 + Math.sin(bgAnimTime * 3 + p.phase) * 0.4;
        ctx.fillStyle = `rgba(167, 243, 208, ${Math.max(0.1, glow)})`;
        ctx.beginPath();
        ctx.arc(p.x * w, p.y * h, p.r * 1.3, 0, Math.PI * 2);
        ctx.fill();
      });

    } else if (currentBgTheme === 'ocean') {
      const grad = ctx.createLinearGradient(0, 0, 0, h);
      grad.addColorStop(0, '#38bdf8');
      grad.addColorStop(0.28, '#0284c7');
      grad.addColorStop(0.7, '#0369a1');
      grad.addColorStop(1, '#082f49');
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, w, h);

      for (let i = 0; i < 6; i++) {
        const sway = Math.sin(bgAnimTime * 0.8 + i) * 35;
        const rx = w * (0.15 + i * 0.14) + sway;
        const rayGrad = ctx.createLinearGradient(rx, 0, rx - 40, h * 0.85);
        rayGrad.addColorStop(0, 'rgba(224, 242, 254, 0.34)');
        rayGrad.addColorStop(1, 'rgba(224, 242, 254, 0)');
        ctx.fillStyle = rayGrad;
        ctx.beginPath();
        ctx.moveTo(rx - 25, 0);
        ctx.lineTo(rx + 35, 0);
        ctx.lineTo(rx + 120, h * 0.9);
        ctx.lineTo(rx - 90, h * 0.9);
        ctx.closePath();
        ctx.fill();
      }

      const tx = ((bgAnimTime * 22) % (w + 180)) - 90;
      const ty = h * 0.42 + Math.sin(bgAnimTime * 1.4) * 16;
      ctx.save();
      ctx.translate(tx, ty);
      ctx.fillStyle = 'rgba(7, 45, 72, 0.55)';
      ctx.beginPath();
      ctx.ellipse(0, 0, 26, 14, -0.1, 0, Math.PI * 2);
      ctx.fill();
      ctx.beginPath();
      ctx.ellipse(28, -2, 8, 6, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();

      bgParticles.forEach(p => {
        p.y -= p.speedY * 1.4;
        if (p.y < -0.05) { p.y = 1.05; p.x = Math.random(); }
        ctx.strokeStyle = 'rgba(255, 255, 255, 0.55)';
        ctx.fillStyle = 'rgba(255, 255, 255, 0.18)';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.arc(p.x * w + Math.sin(bgAnimTime * 2 + p.phase) * 8, p.y * h, p.r, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
      });

    } else if (currentBgTheme === 'sakura') {
      const grad = ctx.createLinearGradient(0, 0, 0, h);
      grad.addColorStop(0, '#60a5fa');
      grad.addColorStop(0.55, '#fbcfe8');
      grad.addColorStop(1, '#fce7f3');
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, w, h);

      const treeCols = ['rgba(244, 114, 182, 0.45)', 'rgba(251, 207, 232, 0.7)'];
      for (let i = 0; i < 9; i++) {
        ctx.fillStyle = treeCols[i % 2];
        const cx = (w / 8) * i + Math.sin(bgAnimTime + i) * 6;
        ctx.beginPath();
        ctx.arc(cx, 35 + (i % 3) * 18, 65, 0, Math.PI * 2);
        ctx.fill();
      }

      bgParticles.forEach(p => {
        p.y += p.speedY * 1.2;
        p.x += Math.sin(bgAnimTime * 1.5 + p.phase) * 0.0015 + 0.0005;
        p.rot += p.rotSpeed;
        if (p.y > 1.05) { p.y = -0.05; p.x = Math.random(); }
        if (p.x > 1.05) p.x = -0.05;
        ctx.save();
        ctx.translate(p.x * w, p.y * h);
        ctx.rotate(p.rot);
        ctx.fillStyle = 'rgba(244, 114, 182, 0.85)';
        ctx.beginPath();
        ctx.ellipse(0, 0, p.r * 1.8, p.r * 0.95, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      });

    } else if (currentBgTheme === 'sunset') {
      const grad = ctx.createLinearGradient(0, 0, 0, h);
      grad.addColorStop(0, '#312e81');
      grad.addColorStop(0.4, '#db2777');
      grad.addColorStop(0.75, '#f97316');
      grad.addColorStop(1, '#fde047');
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, w, h);

      const sunR = 75 + Math.sin(bgAnimTime * 1.5) * 6;
      const sunGrad = ctx.createRadialGradient(w * 0.5, h * 0.65, 10, w * 0.5, h * 0.65, sunR * 2.2);
      sunGrad.addColorStop(0, 'rgba(254, 249, 195, 0.95)');
      sunGrad.addColorStop(0.4, 'rgba(251, 146, 60, 0.45)');
      sunGrad.addColorStop(1, 'rgba(251, 146, 60, 0)');
      ctx.fillStyle = sunGrad;
      ctx.beginPath();
      ctx.arc(w * 0.5, h * 0.65, sunR * 2.2, 0, Math.PI * 2);
      ctx.fill();

    } else if (currentBgTheme === 'galaxy') {
      const grad = ctx.createRadialGradient(w * 0.5, h * 0.4, 20, w * 0.5, h * 0.4, Math.max(w, h));
      grad.addColorStop(0, '#312e81');
      grad.addColorStop(0.5, '#0f172a');
      grad.addColorStop(1, '#020617');
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, w, h);

      bgParticles.forEach(p => {
        const alpha = 0.35 + Math.sin(bgAnimTime * 3.5 + p.phase) * 0.55;
        ctx.fillStyle = `rgba(255, 255, 255, ${Math.max(0.1, alpha)})`;
        ctx.beginPath();
        ctx.arc(p.x * w, p.y * h, p.r * 0.7, 0, Math.PI * 2);
        ctx.fill();
      });

      const shootProgress = (bgAnimTime * 0.45) % 1;
      if (shootProgress < 0.35) {
        const sx = w * (0.9 - shootProgress * 2.2);
        const sy = h * (0.1 + shootProgress * 1.1);
        const sGrad = ctx.createLinearGradient(sx, sy, sx + 90, sy - 45);
        sGrad.addColorStop(0, 'rgba(255,255,255,0.95)');
        sGrad.addColorStop(1, 'rgba(255,255,255,0)');
        ctx.strokeStyle = sGrad;
        ctx.lineWidth = 2.5;
        ctx.beginPath();
        ctx.moveTo(sx, sy);
        ctx.lineTo(sx + 90, sy - 45);
        ctx.stroke();
      }

    } else if (currentBgTheme === 'skycastle') {
      const grad = ctx.createLinearGradient(0, 0, 0, h);
      grad.addColorStop(0, '#fef08a');
      grad.addColorStop(0.45, '#f59e0b');
      grad.addColorStop(1, '#78350f');
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, w, h);

      ctx.save();
      ctx.translate(w * 0.5, h * 0.32);
      ctx.rotate(bgAnimTime * 0.25);
      ctx.strokeStyle = 'rgba(255, 255, 255, 0.32)';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(0, 0, 140, 0, Math.PI * 2);
      ctx.stroke();
      ctx.strokeRect(-98, -98, 196, 196);
      ctx.rotate(Math.PI / 4);
      ctx.strokeRect(-98, -98, 196, 196);
      ctx.restore();

      bgParticles.forEach(p => {
        p.y -= p.speedY * 1.5;
        if (p.y < -0.05) { p.y = 1.05; p.x = Math.random(); }
        ctx.fillStyle = 'rgba(254, 249, 195, 0.85)';
        ctx.beginPath();
        ctx.arc(p.x * w, p.y * h, p.r, 0, Math.PI * 2);
        ctx.fill();
      });

    } else if (currentBgTheme === 'crimson') {
      const grad = ctx.createRadialGradient(w * 0.5, h * 0.85, 30, w * 0.5, h * 0.5, Math.max(w, h));
      grad.addColorStop(0, '#dc2626');
      grad.addColorStop(0.5, '#7f1d1d');
      grad.addColorStop(1, '#180404');
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, w, h);

      bgParticles.forEach(p => {
        p.y -= p.speedY * 2.2;
        p.x += Math.sin(bgAnimTime * 3 + p.phase) * 0.002;
        if (p.y < -0.05) { p.y = 1.05; p.x = Math.random(); }
        ctx.fillStyle = p.phase > 3 ? '#fef08a' : '#f97316';
        ctx.beginPath();
        ctx.arc(p.x * w, p.y * h, p.r * 0.9, 0, Math.PI * 2);
        ctx.fill();
      });
    }

    requestAnimationFrame(renderBgLoop);
  }
  requestAnimationFrame(renderBgLoop);
}

/* =========================================================
   4. 状態管理 & localStorage
========================================================= */
const STORAGE_KEY = 'quest_partner_v10_accounts';
const LEGACY_KEYS = ['quest_partner_v9_accounts', 'quest_partner_v8_accounts', 'quest_partner_v7_accounts', 'quest_partner_v6_accounts'];
const AUDIO_KEY   = 'quest_partner_v10_audio';

let accounts = {};
let currentUserId = null;
let pendingDeleteUserId = null;
let audioSettings = { bgm: true, se: true };

let timerSeconds = 5 * 60;
let timerTotalSeconds = 5 * 60;
let timerInterval = null;
let lastTickMs = 0;
let activeQuestId = null;
let danceFxInterval = null;
let reminderTimer = null;

function todayDateStr() {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

function yesterdayDateStr() {
  const d = new Date();
  d.setDate(d.getDate() - 1);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

function formatMinSec(sec) {
  const s = Math.max(0, Math.floor(sec));
  const m = Math.floor(s / 60);
  const rem = s % 60;
  if (m > 0 && rem > 0) return `${m}分${String(rem).padStart(2, '0')}秒`;
  if (m > 0) return `${m}分`;
  return `${rem}秒`;
}

function loadStorage() {
  try {
    let raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) {
      for (const lk of LEGACY_KEYS) {
        raw = localStorage.getItem(lk);
        if (raw) break;
      }
    }
    if (raw) {
      accounts = JSON.parse(raw);
      Object.values(accounts).forEach(ensureUserSchema);
      saveAllAccounts();
    }
    const aud = localStorage.getItem(AUDIO_KEY) || localStorage.getItem('quest_partner_v9_audio') || localStorage.getItem('quest_partner_v8_audio');
    if (aud) audioSettings = JSON.parse(aud);
  } catch (e) {
    console.error(e);
  }
}

function saveAllAccounts() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(accounts));
}

function saveAudioSettings() {
  localStorage.setItem(AUDIO_KEY, JSON.stringify(audioSettings));
}

function createDefaultUser(name, route) {
  const id = 'u_' + Date.now() + '_' + Math.floor(Math.random() * 1000);
  const randCode = 'QP-' + Math.floor(1000 + Math.random() * 9000);
  return {
    id,
    name,
    route: (ROUTES[route] || route === 'custom') ? route : 'dragon',
    lv: 1,
    exp: 0,
    coins: 200,
    items: { potechi: 2, elixir: 1, switch5: 0 },
    unlockedBgs: ['forest', 'ocean', 'sakura', 'sunset'],
    activeBg: 'forest',
    unlockedAccs: [],
    equippedAccs: [],
    vouchers: [],
    friends: [
      { id: 'f_1', name: 'りく', lv: 5, route: 'dragon', code: 'QP-7711', lastYell: 0 },
      { id: 'f_2', name: 'なおき', lv: 12, route: 'mecha', code: 'QP-4429', lastYell: 0 },
      { id: 'f_3', name: 'さく', lv: 22, route: 'spirit', code: 'QP-9933', lastYell: 0 }
    ],
    quests: [
      { id: 'q_init_1', title: '📚 まずは5分集中テスト！', minutes: 5, focusedSeconds: 0, periodDays: 1, intervalDays: 1, remainingRuns: 1 }
    ],
    activeQuestId: 'q_init_1',
    history: ['📚 集中勉強', '💪 筋トレ・運動', '🧹 部屋・机の片付け'],
    weeklyLog: {},
    totalMinutes: 0,
    totalQuests: 0,
    inviteCode: randCode,
    redeemedCodes: [],
    loginStreak: 0,
    maxStreak: 0,
    lastLoginDate: '',
    lastClaimedDate: '',
    unlockedTrophies: ['t_start'],
    equippedTitle: 't_start',
    customChar: {
      routeName: 'フェニックス育成ルート',
      emoji: '🦊',
      color: '#10b981',
      stages: ['チビキツネ', '炎尾の狐', '天狐の守護者', '創世の九尾神'],
      quotes: ['燃えてきたぜ！', '限界を超えろ！', 'お前ならできる！'],
      imageData: ''
    }
  };
}

function ensureUserSchema(u) {
  if (!u.route || (!ROUTES[u.route] && u.route !== 'custom')) u.route = 'dragon';
  if (!u.unlockedBgs) u.unlockedBgs = ['forest', 'ocean', 'sakura', 'sunset'];
  if (!u.activeBg || !BG_THEMES[u.activeBg]) u.activeBg = 'forest';
  if (!u.unlockedAccs) u.unlockedAccs = [];
  if (!u.equippedAccs) u.equippedAccs = [];
  if (!u.vouchers) u.vouchers = [];
  if (!u.items) u.items = { potechi: 0, elixir: 0, switch5: 0 };
  if (!u.friends) u.friends = [];
  if (!u.quests) u.quests = [];
  u.quests.forEach(q => {
    if (typeof q.focusedSeconds !== 'number') q.focusedSeconds = 0;
  });
  if (!u.history) u.history = [];
  if (!u.weeklyLog) u.weeklyLog = {};
  if (!u.redeemedCodes) u.redeemedCodes = [];
  if (!u.customChar) u.customChar = createDefaultUser('tmp', 'custom').customChar;

  if (typeof u.loginStreak !== 'number') u.loginStreak = 0;
  if (typeof u.maxStreak !== 'number') u.maxStreak = u.loginStreak;
  if (!u.lastLoginDate) u.lastLoginDate = '';
  if (!u.lastClaimedDate) u.lastClaimedDate = '';
  if (!u.unlockedTrophies) u.unlockedTrophies = ['t_start'];
  const validIds = TROPHIES.map(t => t.id);
  u.unlockedTrophies = u.unlockedTrophies.filter(id => validIds.includes(id));
  if (!u.unlockedTrophies.includes('t_start')) u.unlockedTrophies.unshift('t_start');
  if (!u.equippedTitle || !validIds.includes(u.equippedTitle)) u.equippedTitle = 't_start';
}

function getCurrentUser() {
  const u = accounts[currentUserId];
  if (u) ensureUserSchema(u);
  return u;
}

/* =========================================================
   5. Web Audio API サウンド合成
========================================================= */
let audioCtx = null;
let bgmLoopTimer = null;
let bgmStep = 0;

function initAudio() {
  if (!audioCtx) {
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (Ctx) audioCtx = new Ctx();
  }
  if (audioCtx && audioCtx.state === 'suspended') audioCtx.resume();
}

function playTone(freq, duration, type = 'sine', vol = 0.08, delay = 0) {
  if (!audioSettings.se && type !== 'bgm') return;
  if (!audioSettings.bgm && type === 'bgm') return;
  initAudio();
  if (!audioCtx) return;

  const osc = audioCtx.createOscillator();
  const gain = audioCtx.createGain();
  osc.type = type === 'bgm' ? 'triangle' : type;
  osc.frequency.setValueAtTime(freq, audioCtx.currentTime + delay);

  gain.gain.setValueAtTime(vol, audioCtx.currentTime + delay);
  gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + delay + duration);

  osc.connect(gain);
  gain.connect(audioCtx.destination);
  osc.start(audioCtx.currentTime + delay);
  osc.stop(audioCtx.currentTime + delay + duration);
}

function playSE(kind) {
  if (!audioSettings.se) return;
  if (kind === 'click') playTone(580, 0.08, 'sine', 0.07);
  else if (kind === 'buy') {
    playTone(523.25, 0.1, 'triangle', 0.1, 0);
    playTone(783.99, 0.18, 'triangle', 0.1, 0.08);
  } else if (kind === 'levelup') {
    [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => playTone(f, 0.22, 'triangle', 0.12, i * 0.09));
  } else if (kind === 'clear') {
    [440, 554.37, 659.25, 880].forEach((f, i) => playTone(f, 0.25, 'sine', 0.12, i * 0.1));
  }
}

function startBGM() {
  stopBGM();
  if (!audioSettings.bgm) return;
  const melody = [261.63, 329.63, 392.00, 329.63, 293.66, 349.23, 440.00, 349.23];
  bgmStep = 0;
  bgmLoopTimer = setInterval(() => {
    if (!audioSettings.bgm || !timerInterval) return;
    playTone(melody[bgmStep % melody.length], 0.22, 'bgm', 0.045);
    bgmStep++;
  }, 420);
}

function stopBGM() {
  if (bgmLoopTimer) {
    clearInterval(bgmLoopTimer);
    bgmLoopTimer = null;
  }
}

function toggleAudioSetting(key) {
  audioSettings[key] = !audioSettings[key];
  saveAudioSettings();
  updateAudioButtonsUI();
  updateVisualTimerRender();
  if (key === 'bgm') {
    if (audioSettings.bgm && timerInterval) startBGM();
    else stopBGM();
  }
  playSE('click');
}

function updateAudioButtonsUI() {
  const tBgm = document.getElementById('title-bgm-btn');
  const tSe = document.getElementById('title-se-btn');
  if (tBgm) {
    tBgm.textContent = `🎵 BGM: ${audioSettings.bgm ? 'ON' : 'OFF'}`;
    tBgm.classList.toggle('active', audioSettings.bgm);
  }
  if (tSe) {
    tSe.textContent = `🔊 効果音: ${audioSettings.se ? 'ON' : 'OFF'}`;
    tSe.classList.toggle('active', audioSettings.se);
  }
  const sBgm = document.getElementById('set-bgm-btn');
  const sSe = document.getElementById('set-se-btn');
  if (sBgm) {
    sBgm.textContent = audioSettings.bgm ? 'ON' : 'OFF';
    sBgm.style.background = audioSettings.bgm ? 'var(--success)' : '#9ca3af';
  }
  if (sSe) {
    sSe.textContent = audioSettings.se ? 'ON' : 'OFF';
    sSe.style.background = audioSettings.se ? 'var(--success)' : '#9ca3af';
  }
}

/* =========================================================
   6. アカウント管理＆連続ログインボーナス
========================================================= */
function renderAccountList() {
  const listEl = document.getElementById('account-list');
  const ids = Object.keys(accounts);
  if (ids.length === 0) {
    listEl.innerHTML = `<div style="font-size:13px; color:#e0e7ff; text-align:center; padding:10px;">まだプレイヤーがいません。下から新規作成してね！</div>`;
    return;
  }
  listEl.innerHTML = ids.map(id => {
    const u = accounts[id];
    ensureUserSchema(u);
    const rName = u.route === 'custom' ? (u.customChar.routeName || 'オリジナル') : ROUTES[u.route].name;
    const emoji = u.route === 'custom' ? (u.customChar.emoji || '🎨') : ROUTES[u.route].emoji;
    return `
      <div class="account-item">
        <div style="flex:1; cursor:pointer;" onclick="loginAccount('${id}')">
          <div style="font-weight:900; font-size:15px;">${emoji} ${escapeHtml(u.name)} <span style="font-size:12px; color:#4f46e5;">Lv.${u.lv}</span></div>
          <div style="font-size:11px; color:#6b7280;">${escapeHtml(rName)} / 🪙${u.coins} / 🔥${u.loginStreak || 1}日連続</div>
        </div>
        <button style="background:#4f46e5; color:#fff; padding:7px 12px; font-size:12px;" onclick="loginAccount('${id}')">選択</button>
        <button style="background:#fee2e2; color:#dc2626; padding:7px 10px; font-size:13px;" title="アカウント削除" onclick="openDeleteAccountModal('${id}')">🗑️</button>
      </div>
    `;
  }).join('');
}

function createAccount() {
  const name = document.getElementById('new-user-name').value.trim() || 'りく';
  const route = document.getElementById('new-user-route').value;
  const wantNotif = document.getElementById('new-user-notif')?.checked;
  const user = createDefaultUser(name, route);
  accounts[user.id] = user;
  saveAllAccounts();
  document.getElementById('new-user-name').value = '';
  loginAccount(user.id);
  if (wantNotif) requestBrowserNotification();
}

function loginAccount(id) {
  if (!accounts[id]) return;
  currentUserId = id;
  const u = getCurrentUser();
  document.getElementById('title-screen').style.display = 'none';
  playSE('click');

  syncActiveQuestStateFromUser(u);

  processDailyLogin(u);
  checkTrophies(u, false);
  refreshAllUI();
  startReminderLoop();
}

function syncActiveQuestStateFromUser(u) {
  const hintEl = document.getElementById('vt-hint-label');
  if (!u || !u.quests || u.quests.length === 0) {
    activeQuestId = null;
    timerTotalSeconds = 25 * 60;
    timerSeconds = 25 * 60;
    document.getElementById('timer-current-task').textContent = 'フリータイマー（文字盤をタップ/ドラッグで時間設定可）';
    if (hintEl) hintEl.textContent = '🔄 フリーモード：白い文字盤の目盛りをなぞって時間をセットできます';
    updateTimerDisplay();
    return;
  }
  let target = u.quests.find(q => q.id === u.activeQuestId) || u.quests[0];
  activeQuestId = target.id;
  u.activeQuestId = target.id;
  const reqSec = target.minutes * 60;
  const doneSec = Math.min(reqSec, target.focusedSeconds || 0);
  timerTotalSeconds = reqSec;
  timerSeconds = Math.max(0, reqSec - doneSec);
  document.getElementById('timer-current-task').textContent = `🎯 選択中: ${target.title}`;
  if (hintEl) hintEl.textContent = '🔴 時間が経過するごとに赤い目盛りブロックが1つずつ消えていきます';
  updateTimerDisplay();
}

function processDailyLogin(u) {
  const today = todayDateStr();
  const yesterday = yesterdayDateStr();

  if (u.lastLoginDate !== today) {
    if (u.lastLoginDate === yesterday) {
      u.loginStreak = (u.loginStreak || 0) + 1;
    } else {
      u.loginStreak = 1;
    }
    u.lastLoginDate = today;
    if (u.loginStreak > (u.maxStreak || 0)) {
      u.maxStreak = u.loginStreak;
    }
    saveAllAccounts();
  }

  if (u.lastClaimedDate !== today) {
    openLoginBonusModal(false);
  }
}

function openLoginBonusModal(manualCheck) {
  const u = getCurrentUser();
  if (!u) return;
  const today = todayDateStr();
  const claimedToday = (u.lastClaimedDate === today);
  const streak = Math.max(1, u.loginStreak || 1);
  const dayCycleIndex = (streak - 1) % 7;
  const todayReward = LOGIN_REWARDS[dayCycleIndex];

  document.getElementById('login-streak-subtitle').textContent =
    `🔥 連続ログイン ${streak}日目！（最高記録: ${u.maxStreak || streak}日）`;

  document.getElementById('login-bonus-grid').innerHTML = LOGIN_REWARDS.map((r, idx) => {
    let cls = '';
    if (idx < dayCycleIndex || (idx === dayCycleIndex && claimedToday)) cls = 'claimed';
    else if (idx === dayCycleIndex && !claimedToday) cls = 'today';
    return `
      <div class="login-day-box ${cls}">
        <div style="font-weight:900;">Day ${r.day}</div>
        <div style="margin-top:3px; font-weight:bold;">${r.label}</div>
        <div style="font-size:10px; margin-top:2px;">${cls === 'claimed' ? '✅受取済' : (cls === 'today' ? '🎁本日!' : '')}</div>
      </div>
    `;
  }).join('');

  document.getElementById('login-bonus-reward-text').textContent =
    claimedToday ? '✅ 本日のログインボーナスは受け取り済みです！また明日も来てね！' : `本日の報酬: ${todayReward.desc}`;

  const btn = document.getElementById('btn-claim-login');
  if (claimedToday) {
    btn.textContent = '閉じる';
    btn.style.background = '#6b7280';
    btn.onclick = () => document.getElementById('login-bonus-modal').classList.remove('open');
  } else {
    btn.textContent = '🎁 ボーナスを受け取る！';
    btn.style.background = 'linear-gradient(90deg, #f59e0b, #ea580c)';
    btn.onclick = claimDailyLoginBonus;
  }

  document.getElementById('login-bonus-modal').classList.add('open');
}

function claimDailyLoginBonus() {
  const u = getCurrentUser();
  if (!u) return;
  const today = todayDateStr();
  if (u.lastClaimedDate === today) {
    document.getElementById('login-bonus-modal').classList.remove('open');
    return;
  }
  const streak = Math.max(1, u.loginStreak || 1);
  const reward = LOGIN_REWARDS[(streak - 1) % 7];

  if (reward.type === 'coins') {
    u.coins += reward.val;
  } else if (reward.type === 'potechi') {
    u.items.potechi = (u.items.potechi || 0) + reward.val;
  } else if (reward.type === 'elixir') {
    u.items.elixir = (u.items.elixir || 0) + reward.val;
  } else if (reward.type === 'switch5') {
    u.items.switch5 = (u.items.switch5 || 0) + reward.val;
    u.coins += 500;
  }

  u.lastClaimedDate = today;
  checkTrophies(u, true);
  saveAllAccounts();
  playSE('levelup');
  document.getElementById('login-bonus-modal').classList.remove('open');
  refreshAllUI();
  showToast(`🎁 ログインボーナス獲得！ ${reward.desc}`);
}

function returnToTitle() {
  pauseTimer();
  renderAccountList();
  document.getElementById('title-screen').style.display = 'flex';
}

function openDeleteAccountModal(id) {
  if (!id || !accounts[id]) return;
  pendingDeleteUserId = id;
  const target = accounts[id];
  document.getElementById('delete-modal-text').textContent =
    `プレイヤー「${target.name} (Lv.${target.lv})」のデータを完全に削除しますか？この操作は元に戻せません。`;
  document.getElementById('delete-modal').classList.add('open');
}

function closeDeleteModal() {
  pendingDeleteUserId = null;
  document.getElementById('delete-modal').classList.remove('open');
}

function confirmDeleteAccount() {
  if (!pendingDeleteUserId || !accounts[pendingDeleteUserId]) {
    closeDeleteModal();
    return;
  }
  const deletedName = accounts[pendingDeleteUserId].name;
  const wasCurrent = (pendingDeleteUserId === currentUserId);
  delete accounts[pendingDeleteUserId];
  saveAllAccounts();
  closeDeleteModal();
  showToast(`🗑️ 「${deletedName}」のデータを削除しました`);

  const remainingIds = Object.keys(accounts);
  if (wasCurrent) {
    pauseTimer();
    if (remainingIds.length > 0) {
      currentUserId = remainingIds[0];
      syncActiveQuestStateFromUser(getCurrentUser());
      refreshAllUI();
    } else {
      currentUserId = null;
      currentBgTheme = 'forest';
      renderAccountList();
      document.getElementById('title-screen').style.display = 'flex';
    }
  } else {
    renderAccountList();
  }
}

/* =========================================================
   7. 相棒の4段階進化SVGエンジン
========================================================= */
function getStageIndex(lv) {
  if (lv >= 22) return 3;
  if (lv >= 12) return 2;
  if (lv >= 5) return 1;
  return 0;
}

function getRequiredExp(lv) {
  return Math.floor(100 * Math.pow(1.22, lv - 1));
}

function buildHighQualityPartnerSVG(u, stageIdx, sizePx = 185) {
  const accs = u.equippedAccs || [];
  const hasAura = accs.includes('aura');
  const hasWings = accs.includes('wings');
  const hasCrown = accs.includes('crown');
  const hasShades = accs.includes('shades');
  const hasSword = accs.includes('sword');

  let backAccSVG = '';
  if (hasAura || stageIdx >= 3) {
    backAccSVG += `
      <g class="aura-spin">
        <circle cx="100" cy="105" r="84" fill="none" stroke="url(#goldAuraGrad)" stroke-width="5" stroke-dasharray="18 8"/>
        <circle cx="100" cy="105" r="72" fill="url(#goldAuraFill)"/>
      </g>
    `;
  }
  if (hasWings || stageIdx >= 2) {
    backAccSVG += `
      <g class="wing-flap">
        <path d="M68,94 C14,44 4,94 28,128 C44,138 60,126 70,114 Z" fill="url(#angelWingGrad)" stroke="#94a3b8" stroke-width="2"/>
        <path d="M132,94 C186,44 196,94 172,128 C156,138 140,126 130,114 Z" fill="url(#angelWingGrad)" stroke="#94a3b8" stroke-width="2"/>
      </g>
    `;
  }

  let frontAccSVG = '';
  if (hasCrown || stageIdx >= 3) {
    frontAccSVG += `
      <g transform="translate(0, -4)">
        <polygon points="74,36 82,13 93,28 100,8 107,28 118,13 126,36" fill="url(#goldAuraGrad)" stroke="#78350f" stroke-width="2"/>
        <circle cx="100" cy="19" r="3.5" fill="#ef4444"/>
        <circle cx="84" cy="24" r="2.5" fill="#38bdf8"/>
        <circle cx="116" cy="24" r="2.5" fill="#38bdf8"/>
      </g>
    `;
  }
  if (hasShades) {
    frontAccSVG += `
      <g>
        <rect x="74" y="61" width="22" height="11" rx="3" fill="#090d16" stroke="#f59e0b" stroke-width="1.8"/>
        <rect x="104" y="61" width="22" height="11" rx="3" fill="#090d16" stroke="#f59e0b" stroke-width="1.8"/>
        <line x1="96" y1="65" x2="104" y2="65" stroke="#f59e0b" stroke-width="2.2"/>
        <line x1="77" y1="64" x2="84" y2="69" stroke="rgba(255,255,255,0.45)" stroke-width="1.5"/>
        <line x1="107" y1="64" x2="114" y2="69" stroke="rgba(255,255,255,0.45)" stroke-width="1.5"/>
      </g>
    `;
  }
  if (hasSword || stageIdx >= 2) {
    frontAccSVG += `
      <g transform="translate(154, 72) rotate(16)">
        <polygon points="0,-48 8,26 -8,26" fill="url(#bladeGrad)" stroke="#334155" stroke-width="1.8"/>
        <line x1="0" y1="-42" x2="0" y2="23" stroke="#38bdf8" stroke-width="2.5"/>
        <rect x="-16" y="26" width="32" height="6" rx="2" fill="#f59e0b" stroke="#78350f" stroke-width="1.5"/>
        <rect x="-4" y="32" width="8" height="16" rx="2" fill="#78350f"/>
      </g>
    `;
  }

  let charBodySVG = '';
  const uidPrefix = 'p' + Math.floor(Math.random() * 100000);

  if (u.route === 'custom' && u.customChar && u.customChar.imageData) {
    const c = u.customChar;
    const col = c.color || '#10b981';
    charBodySVG = `
      <clipPath id="${uidPrefix}_clip"><circle cx="100" cy="68" r="32"/></clipPath>
      <rect x="70" y="98" width="60" height="66" rx="18" fill="${col}" stroke="#111827" stroke-width="3"/>
      <path d="M70,110 L42,88" stroke="${col}" stroke-width="14" stroke-linecap="round"/>
      <path d="M130,110 L158,88" stroke="${col}" stroke-width="14" stroke-linecap="round"/>
      <circle cx="100" cy="68" r="35" fill="#fff" stroke="${col}" stroke-width="4"/>
      <image href="${c.imageData}" x="68" y="36" width="64" height="64" clip-path="url(#${uidPrefix}_clip)" preserveAspectRatio="xMidYMid slice"/>
    `;
  } else if (u.route === 'dragon') {
    const wingScale = 0.65 + stageIdx * 0.15;
    const flameBreath = stageIdx >= 1 ? `<path d="M108,82 Q132,76 146,88 Q130,94 112,88 Z" fill="url(#fireBreathGrad)" opacity="0.92"/>` : '';
    const extraHorns = stageIdx >= 2 ? `
      <path d="M84,42 Q68,14 58,20 Q72,30 80,45 Z" fill="#1f2937" stroke="#f97316" stroke-width="1.2"/>
      <path d="M116,42 Q132,14 142,20 Q128,30 120,45 Z" fill="#1f2937" stroke="#f97316" stroke-width="1.2"/>
    ` : '';
    charBodySVG = `
      <g class="wing-flap" transform="translate(100,105) scale(${wingScale}) translate(-100,-105)">
        <path d="M72,96 C26,38 4,62 12,118 C24,104 36,108 44,122 C54,110 64,112 72,116 Z" fill="url(#dragonWingGrad)" stroke="#450a0a" stroke-width="2.5"/>
        <path d="M128,96 C174,38 196,62 188,118 C176,104 164,108 156,122 C146,110 136,112 128,116 Z" fill="url(#dragonWingGrad)" stroke="#450a0a" stroke-width="2.5"/>
      </g>
      <path d="M122,148 Q166,162 178,134 Q162,142 126,138 Z" fill="url(#dragonScaleGrad)" stroke="#450a0a" stroke-width="2"/>
      <polygon points="176,136 190,124 184,142" fill="#f97316"/>
      <ellipse cx="100" cy="130" rx="33" ry="38" fill="url(#dragonScaleGrad)" stroke="#450a0a" stroke-width="2.8"/>
      <path d="M84,104 Q100,109 116,104 L113,156 Q100,162 87,156 Z" fill="url(#dragonBellyGrad)"/>
      <path d="M70,114 L46,102" stroke="url(#dragonScaleGrad)" stroke-width="11" stroke-linecap="round"/>
      <path d="M130,114 L154,102" stroke="url(#dragonScaleGrad)" stroke-width="11" stroke-linecap="round"/>
      <path d="M82,45 Q74,20 66,24 Q76,34 80,47 Z" fill="#111827"/>
      <path d="M118,45 Q126,20 134,24 Q124,34 120,47 Z" fill="#111827"/>
      ${extraHorns}
      <path d="M72,56 Q100,34 128,56 L124,84 Q100,98 76,84 Z" fill="url(#dragonScaleGrad)" stroke="#450a0a" stroke-width="2.8"/>
      <polygon points="80,64 93,68 82,71" fill="#fef08a"/>
      <polygon points="120,64 107,68 118,71" fill="#fef08a"/>
      ${flameBreath}
    `;
  } else if (u.route === 'spirit') {
    const tailCount = stageIdx >= 2 ? 3 : 1;
    let tailsSVG = `<path d="M124,146 Q172,132 166,98" fill="none" stroke="url(#spiritFurGrad)" stroke-width="12" stroke-linecap="round"/>`;
    if (tailCount === 3) {
      tailsSVG += `
        <path d="M126,152 Q180,152 178,120" fill="none" stroke="#f472b6" stroke-width="10" stroke-linecap="round"/>
        <path d="M76,146 Q28,132 34,98" fill="none" stroke="url(#spiritFurGrad)" stroke-width="12" stroke-linecap="round"/>
      `;
    }
    const haloRing = stageIdx >= 1 ? `<ellipse cx="100" cy="30" rx="22" ry="6" fill="none" stroke="#facc15" stroke-width="3"/>` : '';
    charBodySVG = `
      ${tailsSVG}
      <ellipse cx="100" cy="132" rx="31" ry="35" fill="url(#spiritFurGrad)" stroke="#be185d" stroke-width="2.5"/>
      <path d="M75,104 Q100,119 125,104" fill="none" stroke="#ec4899" stroke-width="8" stroke-linecap="round"/>
      <circle cx="100" cy="113" r="6.5" fill="#38bdf8" stroke="#fff" stroke-width="1.8"/>
      <path d="M72,120 L50,104" stroke="url(#spiritFurGrad)" stroke-width="11" stroke-linecap="round"/>
      <path d="M128,120 L150,104" stroke="url(#spiritFurGrad)" stroke-width="11" stroke-linecap="round"/>
      ${haloRing}
      <polygon points="70,56 64,22 92,44" fill="url(#spiritFurGrad)" stroke="#be185d" stroke-width="2.5"/>
      <polygon points="130,56 136,22 108,44" fill="url(#spiritFurGrad)" stroke="#be185d" stroke-width="2.5"/>
      <circle cx="100" cy="70" r="32" fill="url(#spiritFurGrad)" stroke="#be185d" stroke-width="2.5"/>
      <ellipse cx="87" cy="67" rx="4.5" ry="5.5" fill="#1e1b4b"/>
      <ellipse cx="113" cy="67" rx="4.5" ry="5.5" fill="#1e1b4b"/>
    `;
  } else {
    const energyWings = stageIdx >= 2 ? `
      <g class="wing-flap">
        <polygon points="66,102 16,66 26,118 66,118" fill="rgba(56, 189, 248, 0.72)" stroke="#bae6fd" stroke-width="2"/>
        <polygon points="134,102 184,66 174,118 134,118" fill="rgba(56, 189, 248, 0.72)" stroke="#bae6fd" stroke-width="2"/>
      </g>
    ` : '';
    charBodySVG = `
      ${energyWings}
      <rect x="52" y="102" width="14" height="44" rx="5" fill="#334155" stroke="#0f172a" stroke-width="2"/>
      <rect x="134" y="102" width="14" height="44" rx="5" fill="#334155" stroke="#0f172a" stroke-width="2"/>
      <polygon points="55,146 63,146 59,165" fill="#38bdf8"/>
      <polygon points="137,146 145,146 141,165" fill="#38bdf8"/>
      <rect x="67" y="100" width="66" height="64" rx="14" fill="url(#mechaMetalGrad)" stroke="#1e293b" stroke-width="2.8"/>
      <circle cx="100" cy="130" r="14" fill="#0f172a" stroke="#38bdf8" stroke-width="2.5"/>
      <circle cx="100" cy="130" r="8" fill="#38bdf8"/>
      <path d="M67,114 L40,94" stroke="#475569" stroke-width="12" stroke-linecap="round"/>
      <path d="M133,114 L160,94" stroke="#475569" stroke-width="12" stroke-linecap="round"/>
      <line x1="100" y1="38" x2="100" y2="18" stroke="#64748b" stroke-width="4"/>
      <circle cx="100" cy="16" r="6" fill="#facc15"/>
      <rect x="66" y="38" width="68" height="54" rx="15" fill="url(#mechaMetalGrad)" stroke="#1e293b" stroke-width="2.8"/>
      <rect x="75" y="53" width="50" height="22" rx="7" fill="#020617" stroke="#38bdf8" stroke-width="1.5"/>
      <rect x="82" y="61" width="13" height="6" rx="3" fill="#38bdf8"/>
      <rect x="105" y="61" width="13" height="6" rx="3" fill="#38bdf8"/>
    `;
  }

  return `
    <svg viewBox="0 0 200 200" width="${sizePx}" height="${sizePx}" style="filter: drop-shadow(0 6px 12px rgba(0,0,0,0.45));">
      <defs>
        <linearGradient id="dragonScaleGrad" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#ef4444"/><stop offset="55%" stop-color="#991b1b"/><stop offset="100%" stop-color="#450a0a"/>
        </linearGradient>
        <linearGradient id="dragonWingGrad" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#7f1d1d"/><stop offset="60%" stop-color="#dc2626"/><stop offset="100%" stop-color="#f97316"/>
        </linearGradient>
        <linearGradient id="dragonBellyGrad" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#fef3c7"/><stop offset="100%" stop-color="#d97706"/>
        </linearGradient>
        <linearGradient id="fireBreathGrad" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stop-color="#fef08a"/><stop offset="50%" stop-color="#f97316"/><stop offset="100%" stop-color="rgba(220,38,38,0)"/>
        </linearGradient>
        <linearGradient id="spiritFurGrad" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#ffffff"/><stop offset="70%" stop-color="#fce7f3"/><stop offset="100%" stop-color="#f9a8d4"/>
        </linearGradient>
        <linearGradient id="mechaMetalGrad" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#f8fafc"/><stop offset="50%" stop-color="#94a3b8"/><stop offset="100%" stop-color="#334155"/>
        </linearGradient>
        <linearGradient id="goldAuraGrad" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#fef08a"/><stop offset="50%" stop-color="#f59e0b"/><stop offset="100%" stop-color="#b45309"/>
        </linearGradient>
        <radialGradient id="goldAuraFill">
          <stop offset="0%" stop-color="rgba(250, 204, 21, 0.35)"/><stop offset="100%" stop-color="rgba(250, 204, 21, 0)"/>
        </radialGradient>
        <linearGradient id="angelWingGrad" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#ffffff"/><stop offset="100%" stop-color="#e2e8f0"/>
        </linearGradient>
        <linearGradient id="bladeGrad" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stop-color="#f8fafc"/><stop offset="100%" stop-color="#94a3b8"/>
        </linearGradient>
      </defs>
      ${backAccSVG}
      ${charBodySVG}
      ${frontAccSVG}
    </svg>
  `;
}

function addExpToPartner(amount) {
  const u = getCurrentUser();
  if (!u) return;
  const oldStage = getStageIndex(u.lv);
  u.exp += amount;
  let leveledUp = false;
  while (u.exp >= getRequiredExp(u.lv)) {
    u.exp -= getRequiredExp(u.lv);
    u.lv += 1;
    leveledUp = true;
  }
  const newStage = getStageIndex(u.lv);
  checkTrophies(u, true);
  saveAllAccounts();

  if (leveledUp) {
    playSE('levelup');
    if (newStage > oldStage) {
      triggerEvolutionModal(u, newStage);
    } else {
      showToast(`🎉 レベルアップ！ Lv.${u.lv} に到達！`);
      spawnParticle('🎉');
      spawnParticle('✨');
    }
  }
  renderPartner();
}

function triggerEvolutionModal(u, stageIdx) {
  const overlay = document.getElementById('evolution-overlay');
  let charName = u.route === 'custom'
    ? (u.customChar.stages[stageIdx] || '究極形態')
    : ROUTES[u.route].stages[stageIdx];
  document.getElementById('evo-msg').textContent = `相棒が「${charName}（第${stageIdx + 1}形態）」に進化しました！`;
  document.getElementById('evo-avatar-box').innerHTML = buildHighQualityPartnerSVG(u, stageIdx, 200);
  overlay.style.display = 'flex';
  playSE('levelup');
}

function closeEvolutionOverlay() {
  document.getElementById('evolution-overlay').style.display = 'none';
}

function renderPartner() {
  const u = getCurrentUser();
  if (!u) return;
  const stageIdx = getStageIndex(u.lv);
  const reqExp = getRequiredExp(u.lv);
  const nextEvoLvs = [5, 12, 22];
  const nextEvoLv = nextEvoLvs.find(lv => u.lv < lv);

  let routeName = '', charName = '', quotes = [], pColor = '#dc2626';
  if (u.route === 'custom') {
    routeName = u.customChar.routeName || 'オリジナルルート';
    charName = u.customChar.stages[stageIdx] || 'オリジナル相棒';
    quotes = u.customChar.quotes && u.customChar.quotes.length ? u.customChar.quotes : ['一緒に頑張ろう！'];
    pColor = u.customChar.color || '#10b981';
  } else {
    const r = ROUTES[u.route];
    routeName = r.name;
    charName = r.stages[stageIdx];
    quotes = r.quotes;
    pColor = r.color;
  }

  document.documentElement.style.setProperty('--partner-color', pColor);
  document.getElementById('partner-route-badge').textContent = routeName;
  document.getElementById('partner-lv').textContent = u.lv;
  document.getElementById('partner-stage-num').textContent = stageIdx + 1;
  document.getElementById('partner-name').textContent = charName;
  document.getElementById('partner-stats-row').innerHTML = `
    <span class="stat-pill">✨ ${nextEvoLv ? `次の進化まであと ${nextEvoLv - u.lv}Lv` : '究極形態に到達！'}</span>
    <span class="stat-pill">👑 装備 ${(u.equippedAccs || []).length}個</span>
    <span class="stat-pill">⏱️ 累計 ${u.totalMinutes || 0}分</span>
  `;
  document.getElementById('partner-exp').textContent = u.exp;
  document.getElementById('partner-next-exp').textContent = reqExp;
  document.getElementById('partner-exp-bar').style.width = Math.min(100, (u.exp / reqExp) * 100) + '%';

  const qText = quotes[(u.lv + stageIdx) % quotes.length];
  document.getElementById('partner-speech').textContent = qText;
  document.getElementById('avatar-wrapper').innerHTML = buildHighQualityPartnerSVG(u, stageIdx, 185);

  document.getElementById('inv-potechi').textContent = `所持: ${u.items.potechi || 0}`;
  document.getElementById('inv-elixir').textContent = `所持: ${u.items.elixir || 0}`;
  document.getElementById('inv-switch5').textContent = `所持: ${u.items.switch5 || 0}`;
  document.getElementById('use-potechi').disabled = !(u.items.potechi > 0);
  document.getElementById('use-elixir').disabled = !(u.items.elixir > 0);
  document.getElementById('use-switch5').disabled = !(u.items.switch5 > 0);
}

function spawnParticle(char) {
  const wrap = document.getElementById('avatar-wrapper');
  if (!wrap) return;
  const el = document.createElement('div');
  el.className = 'fx-particle';
  el.textContent = char;
  el.style.left = (35 + Math.random() * 110) + 'px';
  el.style.top = (25 + Math.random() * 65) + 'px';
  wrap.appendChild(el);
  setTimeout(() => el.remove(), 950);
}

function useItem(type) {
  const u = getCurrentUser();
  if (!u || !u.items[type] || u.items[type] <= 0) return;
  const expMap = { potechi: 30, elixir: 120, switch5: 350 };
  const nameMap = { potechi: '🥔 ポテチ', elixir: '🧪 幻の薬', switch5: '🎮 Switch５' };
  u.items[type] -= 1;
  playSE('buy');
  showToast(`${nameMap[type]}を使用！ +${expMap[type]} EXP`);
  spawnParticle('⚡');
  addExpToPartner(expMap[type]);
}

/* =========================================================
   8. トロフィー・称号＆図鑑システム
========================================================= */
function checkTrophies(u, notifyNew) {
  if (!u) return;
  if (!u.unlockedTrophies) u.unlockedTrophies = ['t_start'];
  let newlyUnlocked = [];
  TROPHIES.forEach(t => {
    if (!u.unlockedTrophies.includes(t.id) && t.check(u)) {
      u.unlockedTrophies.push(t.id);
      newlyUnlocked.push(t);
    }
  });
  if (newlyUnlocked.length > 0) {
    saveAllAccounts();
    if (notifyNew) {
      const first = newlyUnlocked[0];
      showToast(`🏅 新称号獲得！「${first.title}」`);
    }
  }
}

function equipTitle(trophyId) {
  const u = getCurrentUser();
  if (!u || !u.unlockedTrophies.includes(trophyId)) return;
  u.equippedTitle = trophyId;
  saveAllAccounts();
  playSE('click');
  refreshAllUI();
  const t = TROPHIES.find(x => x.id === trophyId);
  if (t) showToast(`🎖️ 称号「${t.title}」を装備しました！`);
}

function switchZukanSubTab(sub, btnEl) {
  document.querySelectorAll('.sub-tab-btn').forEach(b => b.classList.remove('active'));
  if (btnEl) btnEl.classList.add('active');
  document.getElementById('zukan-sub-trophies').style.display = (sub === 'trophies') ? 'block' : 'none';
  document.getElementById('zukan-sub-evolution').style.display = (sub === 'evolution') ? 'block' : 'none';
  document.getElementById('zukan-sub-stats').style.display = (sub === 'stats') ? 'block' : 'none';
  playSE('click');
}

function renderZukanAndTrophies() {
  const u = getCurrentUser();
  if (!u) return;
  checkTrophies(u, false);

  const unlocked = u.unlockedTrophies || ['t_start'];
  document.getElementById('trophy-count-badge').textContent = `${unlocked.length} / ${TROPHIES.length}`;

  const eqObj = TROPHIES.find(t => t.id === u.equippedTitle) || TROPHIES[0];
  document.getElementById('zukan-active-title').textContent = `${eqObj.icon} ${eqObj.title}`;

  document.getElementById('trophy-grid').innerHTML = TROPHIES.map(t => {
    const isOwned = unlocked.includes(t.id);
    const isEquipped = (u.equippedTitle === t.id);
    return `
      <div class="select-card ${isEquipped ? 'active' : ''} ${!isOwned ? 'locked' : ''}" onclick="${isOwned ? `equipTitle('${t.id}')` : ''}" style="cursor:${isOwned ? 'pointer' : 'default'};">
        <div>
          <div style="font-size:22px;">${isOwned ? t.icon : '🔒'}</div>
          <div style="font-weight:900; font-size:12px; margin-top:2px;">${isOwned ? t.title : '？？？'}</div>
          <div style="font-size:10px; color:var(--text-sub); margin-top:2px;">${t.desc}</div>
        </div>
        <div style="font-size:10px; font-weight:bold; color:${isEquipped ? '#059669' : (isOwned ? '#4f46e5' : '#9ca3af')};">
          ${isEquipped ? '✓ 装備中' : (isOwned ? 'タップで装備' : '未獲得')}
        </div>
      </div>
    `;
  }).join('');

  const maxStageReached = getStageIndex(u.lv);
  const routeKeys = ['dragon', 'spirit', 'mecha'];
  let dexHtml = '';
  routeKeys.forEach(rk => {
    const r = ROUTES[rk];
    dexHtml += `<div style="font-weight:900; font-size:13px; margin:10px 0 6px; color:${r.color};">${r.emoji} ${r.name}</div>`;
    dexHtml += `<div class="grid-2col">`;
    r.stages.forEach((stName, sIdx) => {
      const isCurrentRoute = (u.route === rk);
      const unlockedForm = (isCurrentRoute && maxStageReached >= sIdx) || (u.lv >= [1, 5, 12, 22][sIdx] && sIdx === 0);
      const dummyU = { route: rk, equippedAccs: [] };
      const reqLv = [1, 5, 12, 22][sIdx];
      dexHtml += `
        <div class="select-card ${unlockedForm ? '' : 'locked'}" style="text-align:center;">
          <div style="font-size:10px; font-weight:bold; color:var(--text-sub);">第${sIdx + 1}形態 (Lv.${reqLv}〜)</div>
          <div style="margin:2px auto; filter:${unlockedForm ? 'none' : 'brightness(0) opacity(0.35)'};">
            ${buildHighQualityPartnerSVG(dummyU, sIdx, 86)}
          </div>
          <div style="font-weight:900; font-size:12px;">${unlockedForm ? stName : '？？？'}</div>
          <div style="font-size:10px; color:var(--text-sub);">${unlockedForm ? r.stageDesc[sIdx] : `Lv.${reqLv}到達で解放`}</div>
        </div>
      `;
    });
    dexHtml += `</div>`;
  });
  document.getElementById('evolution-dex-list').innerHTML = dexHtml;
}

/* =========================================================
   9. フレンド・ランキング・ショップ・きせかえ・クエスト・実時間タイマー
========================================================= */
function addFriend() {
  const u = getCurrentUser();
  if (!u) return;
  const code = document.getElementById('friend-id-input').value.trim().toUpperCase();
  if (!code) {
    showToast('⚠️ フレンドIDを入力してください');
    return;
  }
  if (code === u.inviteCode) {
    showToast('⚠️ 自分のIDは登録できません');
    return;
  }
  if (u.friends.some(f => f.code === code)) {
    showToast('⚠️ すでに登録されているフレンドです');
    return;
  }
  const routePool = ['dragon', 'spirit', 'mecha'];
  u.friends.push({
    id: 'f_' + Date.now(),
    name: 'フレンドチャレンジャー',
    lv: Math.floor(2 + Math.random() * 18),
    route: routePool[Math.floor(Math.random() * routePool.length)],
    code,
    lastYell: 0
  });
  saveAllAccounts();
  document.getElementById('friend-id-input').value = '';
  renderFriends();
  renderRanking();
  playSE('buy');
  showToast('🤝 フレンドを追加しました！エール応援ができます！');
}

function sendYell(fId) {
  const u = getCurrentUser();
  if (!u) return;
  const f = u.friends.find(item => item.id === fId);
  if (!f) return;
  const now = Date.now();
  if (now - (f.lastYell || 0) < 1000 * 60 * 60) {
    showToast('⏰ エールは1時間に1回送ることができます');
    return;
  }
  f.lastYell = now;
  u.coins += 25;
  addExpToPartner(40);
  saveAllAccounts();
  renderFriends();
  playSE('levelup');
  showToast(`🔥 ${f.name}にエールを送りました！ 🪙+25 / EXP+40 獲得！`);
}

function renderFriends() {
  const u = getCurrentUser();
  if (!u) return;
  const box = document.getElementById('friend-list-box');
  if (!u.friends || u.friends.length === 0) {
    box.innerHTML = `<div style="font-size:12px; color:var(--text-sub); padding:6px;">まだフレンドがいません。IDを入力して追加しよう！</div>`;
    return;
  }
  box.innerHTML = u.friends.map(f => `
    <div class="quest-item">
      <div>
        <div style="font-weight:800; font-size:13px;">🧑‍🤝‍🧑 ${escapeHtml(f.name)} <span style="font-size:11px; color:#4f46e5;">(Lv.${f.lv})</span></div>
        <div style="font-size:11px; color:var(--text-sub);">ID: ${escapeHtml(f.code)}</div>
      </div>
      <div style="display:flex; gap:5px;">
        <button style="background:#f59e0b; color:#fff; padding:7px 12px; font-size:11px;" onclick="sendYell('${f.id}')">🔥 エールを送る</button>
      </div>
    </div>
  `).join('');
}

function renderRanking() {
  const u = getCurrentUser();
  if (!u) return;
  const eqObj = TROPHIES.find(t => t.id === u.equippedTitle) || TROPHIES[0];
  const allList = [
    { name: `${u.name} [${eqObj.title}]`, lv: u.lv, totalMin: u.totalMinutes || 0, isMe: true },
    { name: 'なおき [集中の達人]', lv: 18, totalMin: 480, isMe: false },
    { name: 'さく [天空の覇者]', lv: 25, totalMin: 720, isMe: false },
    { name: 'りく [集中ビギナー]', lv: 8, totalMin: 210, isMe: false }
  ];
  allList.sort((a, b) => b.totalMin - a.totalMin);

  document.getElementById('ranking-list-box').innerHTML = allList.map((r, i) => `
    <div style="display:flex; align-items:center; justify-content:space-between; padding:8px 10px; background:${r.isMe ? '#eef2ff' : '#fff'}; border:1px solid #e5e7eb; border-radius:10px; margin-bottom:6px;">
      <div style="display:flex; align-items:center; gap:8px;">
        <span style="font-weight:900; font-size:14px; color:${i === 0 ? '#f59e0b' : '#6b7280'};">${i + 1}位</span>
        <span style="font-weight:800; font-size:12px; color:${r.isMe ? '#4f46e5' : '#1f2937'};">${escapeHtml(r.name)}</span>
      </div>
      <div style="font-size:11px; color:var(--text-sub); white-space:nowrap;">Lv.${r.lv} / ${r.totalMin}分</div>
    </div>
  `).join('');
}

function equipBackground(bgId) {
  const u = getCurrentUser();
  if (!u || !u.unlockedBgs.includes(bgId)) return;
  u.activeBg = bgId;
  currentBgTheme = bgId;
  saveAllAccounts();
  renderWardrobe();
  playSE('click');
  showToast(`🖼️ 背景を「${BG_THEMES[bgId].name}」に変更しました！`);
}

function buyBackground(bgId) {
  const u = getCurrentUser();
  const item = BG_THEMES[bgId];
  if (!u || !item) return;
  if (u.unlockedBgs.includes(bgId)) {
    equipBackground(bgId);
    return;
  }
  if (u.coins < item.price) {
    showToast(`🪙 コインが足りません！（必要: ${item.price}）`);
    return;
  }
  u.coins -= item.price;
  u.unlockedBgs.push(bgId);
  u.activeBg = bgId;
  currentBgTheme = bgId;
  checkTrophies(u, true);
  saveAllAccounts();
  playSE('buy');
  refreshAllUI();
  showToast(`✨ 豪華背景「${item.name}」を購入＆適用しました！`);
}

function toggleAccessory(accId) {
  const u = getCurrentUser();
  if (!u || !u.unlockedAccs.includes(accId)) return;
  const idx = u.equippedAccs.indexOf(accId);
  if (idx >= 0) {
    u.equippedAccs.splice(idx, 1);
    showToast(`外しました: ${ACCESSORIES[accId].name}`);
  } else {
    u.equippedAccs.push(accId);
    showToast(`装備しました: ${ACCESSORIES[accId].name}`);
  }
  saveAllAccounts();
  renderPartner();
  renderWardrobe();
  playSE('click');
}

function buyAccessory(accId) {
  const u = getCurrentUser();
  const item = ACCESSORIES[accId];
  if (!u || !item) return;
  if (u.unlockedAccs.includes(accId)) {
    toggleAccessory(accId);
    return;
  }
  if (u.coins < item.price) {
    showToast(`🪙 コインが足りません！（必要: ${item.price}）`);
    return;
  }
  u.coins -= item.price;
  u.unlockedAccs.push(accId);
  if (!u.equippedAccs.includes(accId)) u.equippedAccs.push(accId);
  checkTrophies(u, true);
  saveAllAccounts();
  playSE('buy');
  refreshAllUI();
  showToast(`👑 「${item.name}」を購入＆装着しました！`);
}

function renderWardrobe() {
  const u = getCurrentUser();
  if (!u) return;

  document.getElementById('bg-wardrobe-grid').innerHTML = Object.values(BG_THEMES).map(bg => {
    const owned = u.unlockedBgs.includes(bg.id);
    const active = u.activeBg === bg.id;
    return `
      <div class="select-card ${active ? 'active' : ''} ${!owned ? 'locked' : ''}">
        <div>
          <div style="font-weight:800; font-size:13px;">${bg.name}</div>
          <div style="font-size:11px; color:var(--text-sub); margin-top:2px;">${bg.desc}</div>
        </div>
        ${owned
          ? `<button style="background:${active ? '#10b981' : '#4f46e5'}; color:#fff; padding:6px; font-size:12px;" onclick="equipBackground('${bg.id}')">${active ? '✓ 適用中' : 'きせかえる'}</button>`
          : `<button style="background:#f59e0b; color:#fff; padding:6px; font-size:12px;" onclick="buyBackground('${bg.id}')">🪙 ${bg.price} で解放</button>`
        }
      </div>
    `;
  }).join('');

  document.getElementById('acc-wardrobe-grid').innerHTML = Object.values(ACCESSORIES).map(acc => {
    const owned = u.unlockedAccs.includes(acc.id);
    const equipped = u.equippedAccs.includes(acc.id);
    return `
      <div class="select-card ${equipped ? 'active' : ''} ${!owned ? 'locked' : ''}">
        <div>
          <div style="font-weight:800; font-size:13px;">${acc.name}</div>
          <div style="font-size:11px; color:var(--text-sub); margin-top:2px;">${acc.desc}</div>
        </div>
        ${owned
          ? `<button style="background:${equipped ? '#10b981' : '#6366f1'}; color:#fff; padding:6px; font-size:12px;" onclick="toggleAccessory('${acc.id}')">${equipped ? '✓ 装着中（外す）' : '装着する'}</button>`
          : `<button style="background:#f59e0b; color:#fff; padding:6px; font-size:12px;" onclick="buyAccessory('${acc.id}')">🪙 ${acc.price} で購入</button>`
        }
      </div>
    `;
  }).join('');
}

function renderShopLists() {
  const u = getCurrentUser();
  if (!u) return;

  document.getElementById('shop-bg-list').innerHTML = Object.values(BG_THEMES)
    .filter(bg => bg.price > 0)
    .map(bg => {
      const owned = u.unlockedBgs.includes(bg.id);
      return `
        <div class="quest-item">
          <div>
            <div style="font-weight:bold;">${bg.name}</div>
            <div style="font-size:12px; color:var(--text-sub);">${bg.desc}</div>
          </div>
          ${owned
            ? `<button style="background:#10b981; color:#fff; padding:8px 12px;" onclick="equipBackground('${bg.id}')">所持済・適用</button>`
            : `<button style="background:#f59e0b; color:#fff; padding:8px 14px;" onclick="buyBackground('${bg.id}')">🪙 ${bg.price}</button>`
          }
        </div>
      `;
    }).join('');

  document.getElementById('shop-acc-list').innerHTML = Object.values(ACCESSORIES).map(acc => {
    const owned = u.unlockedAccs.includes(acc.id);
    const equipped = u.equippedAccs.includes(acc.id);
    return `
      <div class="quest-item">
        <div>
          <div style="font-weight:bold;">${acc.name}</div>
          <div style="font-size:12px; color:var(--text-sub);">${acc.desc}</div>
        </div>
        ${owned
          ? `<button style="background:${equipped ? '#10b981' : '#4f46e5'}; color:#fff; padding:8px 12px;" onclick="toggleAccessory('${acc.id}')">${equipped ? '装着中' : '装着する'}</button>`
          : `<button style="background:#f59e0b; color:#fff; padding:8px 14px;" onclick="buyAccessory('${acc.id}')">🪙 ${acc.price}</button>`
        }
      </div>
    `;
  }).join('');
}

function calcQuestRewards(minutes) {
  const coins = Math.max(15, Math.round(minutes * 2.4));
  const exp = Math.max(25, Math.round(minutes * 3.6));
  let potechi = 0, elixir = 0, switch5 = 0;
  if (minutes >= 120) { switch5 = Math.floor(minutes / 60); elixir = 2; potechi = 2; }
  else if (minutes >= 90) { switch5 = 1; elixir = 2; potechi = 1; }
  else if (minutes >= 60) { switch5 = 1; elixir = 1; potechi = 1; }
  else if (minutes >= 45) { elixir = 2; potechi = 1; }
  else if (minutes >= 25) { elixir = 1; potechi = 1; }
  else { potechi = 1; }
  return { coins, exp, potechi, elixir, switch5 };
}

function getSelectedQuestMinutes() {
  const sel = document.getElementById('quest-min-input').value;
  if (sel === 'custom') {
    const v = parseInt(document.getElementById('quest-custom-min-val').value, 10);
    return Math.min(360, Math.max(1, isNaN(v) ? 20 : v));
  }
  return parseInt(sel, 10) || 25;
}

function onQuestMinSelectChange() {
  const sel = document.getElementById('quest-min-input').value;
  document.getElementById('quest-custom-min-row').style.display = (sel === 'custom') ? 'flex' : 'none';
  updateQuestRewardPreview();
}

function updateQuestRewardPreview() {
  const min = getSelectedQuestMinutes();
  const r = calcQuestRewards(min);
  const parts = [];
  if (r.switch5) parts.push(`🎮Switch５×${r.switch5}`);
  if (r.elixir) parts.push(`🧪幻の薬×${r.elixir}`);
  if (r.potechi) parts.push(`🥔ポテチ×${r.potechi}`);
  document.getElementById('quest-reward-preview').textContent =
    `🎁 達成報酬予定: 🪙+${r.coins} / EXP+${r.exp} / ${parts.join(' + ')}`;
}

function toggleCustomDaysInput() {
  const p = document.getElementById('quest-period-input').value;
  const iv = document.getElementById('quest-interval-input').value;
  document.getElementById('quest-custom-sched-row').style.display =
    (p === 'custom' || iv === 'custom') ? 'grid' : 'none';
}
function toggleCustomIntervalInput() { toggleCustomDaysInput(); }

function addCustomQuest() {
  const u = getCurrentUser();
  if (!u) return;
  const title = document.getElementById('quest-title-input').value.trim();
  if (!title) {
    showToast('⚠️ クエスト名を入力してください');
    return;
  }
  const minutes = getSelectedQuestMinutes();
  const pVal = document.getElementById('quest-period-input').value;
  const ivVal = document.getElementById('quest-interval-input').value;

  const periodDays = pVal === 'custom' ? (parseInt(document.getElementById('quest-custom-days').value, 10) || 7) : parseInt(pVal, 10);
  const intervalDays = ivVal === 'custom' ? (parseInt(document.getElementById('quest-custom-interval').value, 10) || 1) : parseInt(ivVal, 10);
  const totalRuns = periodDays <= 1 ? 1 : Math.max(1, Math.ceil(periodDays / intervalDays));

  const newQuest = {
    id: 'q_' + Date.now(),
    title,
    minutes,
    focusedSeconds: 0,
    periodDays,
    intervalDays,
    remainingRuns: totalRuns
  };
  u.quests.unshift(newQuest);

  if (!u.history.includes(title)) {
    u.history.unshift(title);
    if (u.history.length > 8) u.history.pop();
  }

  document.getElementById('quest-title-input').value = '';
  saveAllAccounts();

  if (!timerInterval && !activeQuestId) {
    syncActiveQuestStateFromUser(u);
  }
  renderQuests();
  renderHistoryChips();
  updateReminderBanner();
  playSE('click');
  showToast(`➕ 「${title}」を登録しました！（${minutes}分の集中で達成）`);
}

function quickCategoryStart(title, minutes) {
  const u = getCurrentUser();
  if (!u) return;
  const q = { id: 'q_' + Date.now(), title, minutes, focusedSeconds: 0, periodDays: 1, intervalDays: 1, remainingRuns: 1 };
  u.quests.unshift(q);
  if (!u.history.includes(title)) {
    u.history.unshift(title);
    if (u.history.length > 8) u.history.pop();
  }
  saveAllAccounts();
  renderQuests();
  renderHistoryChips();
  selectAndStartQuest(q.id);
}

function renderHistoryChips() {
  const u = getCurrentUser();
  if (!u) return;
  document.getElementById('task-history-chips').innerHTML = (u.history || []).map(h =>
    `<button class="history-chip" onclick="quickCategoryStart('${escapeHtml(h)}', 25)">⚡ ${escapeHtml(h)}</button>`
  ).join('');
}

function isQuestReadyToComplete(q) {
  const requiredSec = (q.minutes || 1) * 60;
  return (q.focusedSeconds || 0) >= requiredSec;
}

function renderQuests() {
  const u = getCurrentUser();
  if (!u) return;
  document.getElementById('pending-count-badge').textContent = `${u.quests.length}件`;

  const html = u.quests.length === 0
    ? `<div style="text-align:center; color:var(--text-sub); font-size:13px; padding:14px;">🎉 未達成クエストはすべて完了！新しいクエストを追加しよう！</div>`
    : u.quests.map(q => {
        const isRunning = (q.id === activeQuestId && !!timerInterval);
        const isSelected = (q.id === activeQuestId);
        const reqSec = q.minutes * 60;
        const doneSec = Math.min(reqSec, q.focusedSeconds || 0);
        const pct = Math.min(100, Math.round((doneSec / reqSec) * 100));
        const canComplete = isQuestReadyToComplete(q);
        const remSec = Math.max(0, reqSec - doneSec);

        const schedLabel = q.periodDays > 1
          ? `<span class="sched-badge">🔁 ${q.periodDays}日間 / ${q.intervalDays}日ごと (残${q.remainingRuns}回)</span>`
          : `<span class="sched-badge">単発</span>`;

        const completeBtnHtml = canComplete
          ? `<button style="background:#f59e0b; color:#fff; padding:7px 10px; font-size:12px;" onclick="completeQuest('${q.id}')">✓ 達成受取</button>`
          : `<button class="btn-locked-complete" onclick="notifyQuestLocked('${q.id}')">🔒 残り${formatMinSec(remSec)}</button>`;

        return `
          <div class="quest-item ${isRunning || isSelected ? 'running' : ''}">
            <div style="flex:1; min-width:0;">
              <div style="font-weight:800; font-size:14px;">${isRunning ? '🔥 ' : ''}${escapeHtml(q.title)}</div>
              <div style="font-size:11px; color:var(--text-sub); margin-top:3px;">
                ${schedLabel} ⏱️ 目標 ${q.minutes}分（経過: ${formatMinSec(doneSec)} / ${pct}%）
              </div>
              <div class="quest-prog-bg"><div class="quest-prog-fill" style="width:${pct}%;"></div></div>
            </div>
            <div class="quest-actions">
              <button style="background:#10b981; color:#fff; padding:7px 11px; font-size:12px;" onclick="selectAndStartQuest('${q.id}')">${isRunning ? '⏱️ 計測中' : '▶ 集中'}</button>
              ${completeBtnHtml}
              <button style="background:#fee2e2; color:#dc2626; padding:7px 9px; font-size:12px;" onclick="deleteQuest('${q.id}')">✕</button>
            </div>
          </div>
        `;
      }).join('');

  document.getElementById('quest-list-home').innerHTML = html;
  document.getElementById('quest-list-tab').innerHTML = html;
}

function notifyQuestLocked(qId) {
  const u = getCurrentUser();
  if (!u) return;
  const q = u.quests.find(item => item.id === qId);
  if (!q) return;
  const remSec = Math.max(0, q.minutes * 60 - (q.focusedSeconds || 0));
  playSE('click');
  showToast(`🔒 達成まであと ${formatMinSec(remSec)}！「▶ 集中」で時間を経過させよう！`);
}

function selectAndStartQuest(qId) {
  const u = getCurrentUser();
  if (!u) return;
  const q = u.quests.find(item => item.id === qId);
  if (!q) return;
  pauseTimer();
  activeQuestId = q.id;
  u.activeQuestId = q.id;
  saveAllAccounts();

  const reqSec = q.minutes * 60;
  const doneSec = Math.min(reqSec, q.focusedSeconds || 0);
  timerTotalSeconds = reqSec;
  timerSeconds = Math.max(0, reqSec - doneSec);
  document.getElementById('timer-current-task').textContent = `🔥 挑戦中: ${q.title}`;
  document.getElementById('vt-hint-label').textContent = '🔴 時間が経過するごとに赤い目盛りブロックが1つずつ消えていきます';
  updateTimerDisplay();
  renderQuests();
  switchTab('home', document.querySelector('.nav-btn'));

  if (timerSeconds === 0) {
    completeQuest(q.id);
  } else {
    startTimer();
  }
}

function deleteQuest(qId) {
  const u = getCurrentUser();
  if (!u) return;
  u.quests = u.quests.filter(q => q.id !== qId);
  if (activeQuestId === qId) {
    pauseTimer();
    activeQuestId = null;
    u.activeQuestId = null;
    syncActiveQuestStateFromUser(u);
  }
  saveAllAccounts();
  renderQuests();
  updateReminderBanner();
}

function completeQuest(qId) {
  const u = getCurrentUser();
  if (!u) return;
  const idx = u.quests.findIndex(q => q.id === qId);
  if (idx === -1) return;
  const q = u.quests[idx];

  if (!isQuestReadyToComplete(q)) {
    notifyQuestLocked(qId);
    return;
  }

  if (activeQuestId === qId) {
    pauseTimer();
    activeQuestId = null;
    u.activeQuestId = null;
  }

  const r = calcQuestRewards(q.minutes);
  u.coins += r.coins;
  u.items.potechi = (u.items.potechi || 0) + r.potechi;
  u.items.elixir = (u.items.elixir || 0) + r.elixir;
  u.items.switch5 = (u.items.switch5 || 0) + r.switch5;
  u.totalMinutes = (u.totalMinutes || 0) + q.minutes;
  u.totalQuests = (u.totalQuests || 0) + 1;

  const todayKey = todayDateStr();
  u.weeklyLog[todayKey] = (u.weeklyLog[todayKey] || 0) + q.minutes;

  if (q.remainingRuns && q.remainingRuns > 1) {
    q.remainingRuns -= 1;
    q.focusedSeconds = 0;
  } else {
    u.quests.splice(idx, 1);
  }

  syncActiveQuestStateFromUser(u);
  if (u.quests.length === 0) {
    document.getElementById('timer-current-task').textContent = '🎉 全クエスト達成！文字盤操作でフリー集中もOK！';
  }

  playSE('clear');
  showToast(`🏆 クエスト達成！ 🪙+${r.coins} / EXP+${r.exp} 獲得！`);
  addExpToPartner(r.exp);
  refreshAllUI();
}

function updateTimerDisplay() {
  const s = Math.max(0, Math.ceil(timerSeconds));
  const elapsed = Math.max(0, timerTotalSeconds - s);
  const pct = timerTotalSeconds > 0 ? Math.min(100, Math.round((elapsed / timerTotalSeconds) * 100)) : 0;
  const fillEl = document.getElementById('timer-prog-fill');
  const elLabel = document.getElementById('timer-elapsed-label');
  const pctLabel = document.getElementById('timer-pct-label');
  if (fillEl) fillEl.style.width = pct + '%';
  if (elLabel) elLabel.textContent = `経過: ${formatMinSec(elapsed)} / 目標: ${formatMinSec(timerTotalSeconds)}`;
  if (pctLabel) pctLabel.textContent = `${pct}%`;

  updateVisualTimerRender();
}

function toggleTimer() {
  if (timerInterval) pauseTimer();
  else startTimer();
}

function startTimer() {
  if (timerInterval) return;
  const u = getCurrentUser();
  if (!u) return;

  if (!activeQuestId && u.quests && u.quests.length > 0) {
    const firstQ = u.quests[0];
    activeQuestId = firstQ.id;
    u.activeQuestId = firstQ.id;
    const reqSec = firstQ.minutes * 60;
    const doneSec = Math.min(reqSec, firstQ.focusedSeconds || 0);
    timerTotalSeconds = reqSec;
    timerSeconds = Math.max(0, reqSec - doneSec);
  }

  if (activeQuestId) {
    const q = u.quests.find(item => item.id === activeQuestId);
    if (q) {
      document.getElementById('timer-current-task').textContent = `🔥 挑戦中: ${q.title}`;
      if (isQuestReadyToComplete(q)) {
        completeQuest(q.id);
        return;
      }
    }
  }

  initAudio();
  document.getElementById('btn-timer-toggle').textContent = '⏸ 一時停止';
  document.getElementById('btn-timer-toggle').style.background = '#f59e0b';
  document.getElementById('partner-stage').classList.add('active-focus');
  document.getElementById('partner-status-tag').textContent = '🔥 集中応援ダンス中！';

  const wrap = document.getElementById('avatar-wrapper');
  wrap.classList.remove('idle-bob');
  wrap.classList.add('intense-dance');

  startBGM();
  danceFxInterval = setInterval(() => {
    const icons = ['🔥', '⚡', '✨', '💪', '🎵'];
    spawnParticle(icons[Math.floor(Math.random() * icons.length)]);
  }, 750);

  lastTickMs = Date.now();
  renderQuests();
  updateVisualTimerRender();

  timerInterval = setInterval(() => {
    const now = Date.now();
    const deltaSec = Math.floor((now - lastTickMs) / 1000);
    if (deltaSec <= 0) return;
    lastTickMs += deltaSec * 1000;

    const curU = getCurrentUser();
    if (!curU) return;

    if (activeQuestId) {
      const q = curU.quests.find(item => item.id === activeQuestId);
      if (q) {
        const reqSec = q.minutes * 60;
        q.focusedSeconds = Math.min(reqSec, (q.focusedSeconds || 0) + deltaSec);
        timerTotalSeconds = reqSec;
        timerSeconds = Math.max(0, reqSec - q.focusedSeconds);
        saveAllAccounts();
        updateTimerDisplay();
        renderQuests();

        if (q.focusedSeconds >= reqSec) {
          const finishedId = q.id;
          pauseTimer();
          completeQuest(finishedId);
        }
        return;
      }
    }

    timerSeconds = Math.max(0, timerSeconds - deltaSec);
    updateTimerDisplay();
    if (timerSeconds <= 0) {
      pauseTimer();
      const mins = Math.max(1, Math.round(timerTotalSeconds / 60));
      const r = calcQuestRewards(mins);
      curU.coins += r.coins;
      curU.totalMinutes += mins;
      const todayKey = todayDateStr();
      curU.weeklyLog[todayKey] = (curU.weeklyLog[todayKey] || 0) + mins;
      addExpToPartner(r.exp);
      refreshAllUI();
      playSE('clear');
      showToast(`⏱️ フリー集中完了！ 🪙+${r.coins} / EXP+${r.exp}`);
      timerSeconds = timerTotalSeconds;
      updateTimerDisplay();
    }
  }, 250);
}

function pauseTimer() {
  if (timerInterval) {
    clearInterval(timerInterval);
    timerInterval = null;
  }
  if (danceFxInterval) {
    clearInterval(danceFxInterval);
    danceFxInterval = null;
  }
  stopBGM();
  saveAllAccounts();
  renderQuests();
  updateVisualTimerRender();
  document.getElementById('btn-timer-toggle').textContent = '▶ スタート';
  document.getElementById('btn-timer-toggle').style.background = '#10b981';
  document.getElementById('partner-stage').classList.remove('active-focus');
  document.getElementById('partner-status-tag').textContent = '待機中';

  const wrap = document.getElementById('avatar-wrapper');
  wrap.classList.remove('intense-dance');
  wrap.classList.add('idle-bob');
}

function resetTimer() {
  pauseTimer();
  const u = getCurrentUser();
  if (activeQuestId && u) {
    const q = u.quests.find(item => item.id === activeQuestId);
    if (q) {
      q.focusedSeconds = 0;
      saveAllAccounts();
      timerTotalSeconds = q.minutes * 60;
      timerSeconds = q.minutes * 60;
      updateTimerDisplay();
      renderQuests();
      showToast('↺ 挑戦中クエストの経過時間をリセットしました');
      return;
    }
  }
  timerSeconds = timerTotalSeconds;
  updateTimerDisplay();
}

function buyItem(type, cost) {
  const u = getCurrentUser();
  if (!u) return;
  if (u.coins < cost) {
    showToast('🪙 コインが足りません！');
    return;
  }
  u.coins -= cost;
  u.items[type] = (u.items[type] || 0) + 1;
  saveAllAccounts();
  playSE('buy');
  refreshAllUI();
  showToast('🛒 アイテムを購入しました！');
}

function buyVoucher(id, title, cost) {
  const u = getCurrentUser();
  if (!u) return;
  if (u.coins < cost) {
    showToast('🪙 コインが足りません！');
    return;
  }
  u.coins -= cost;
  u.vouchers.push({ uid: 'v_' + Date.now(), title });
  saveAllAccounts();
  playSE('buy');
  refreshAllUI();
  showToast(`🎟️ 「${title}」を発行しました！`);
}

function buyCustomVoucher() {
  const name = document.getElementById('custom-voucher-name').value.trim();
  if (!name) {
    showToast('⚠️ サービス券の名前を入力してください');
    return;
  }
  buyVoucher('custom', '🎫 ' + name, 150);
  document.getElementById('custom-voucher-name').value = '';
}

function useVoucher(uid) {
  const u = getCurrentUser();
  if (!u) return;
  const idx = u.vouchers.findIndex(v => v.uid === uid);
  if (idx === -1) return;
  const v = u.vouchers[idx];
  u.vouchers.splice(idx, 1);
  saveAllAccounts();
  playSE('levelup');
  renderVouchers();
  showToast(`🎉 「${v.title}」を使用しました！存分に楽しんで！`);
}

function renderVouchers() {
  const u = getCurrentUser();
  if (!u) return;
  const box = document.getElementById('voucher-inventory-list');
  if (!u.vouchers || u.vouchers.length === 0) {
    box.innerHTML = `<div style="font-size:12px; color:var(--text-sub); padding:6px;">所持しているサービス券はまだありません。</div>`;
    return;
  }
  box.innerHTML = u.vouchers.map(v => `
    <div class="ticket-card">
      <div style="font-weight:800; font-size:13px; color:#92400e;">${escapeHtml(v.title)}</div>
      <button style="background:#f59e0b; color:#fff; padding:6px 12px; font-size:12px;" onclick="useVoucher('${v.uid}')">使う！</button>
    </div>
  `).join('');
}

function copyInviteCode() {
  const code = document.getElementById('my-invite-code').textContent;
  const tmp = document.createElement('textarea');
  tmp.value = code;
  document.body.appendChild(tmp);
  tmp.select();
  document.execCommand('copy');
  document.body.removeChild(tmp);
  showToast(`📋 招待コード「${code}」をコピーしました！`);
}

function redeemCode() {
  const u = getCurrentUser();
  if (!u) return;
  const raw = document.getElementById('promo-code-input').value.trim().toUpperCase();
  if (!raw) return;

  if (raw === 'DEV777') {
    u.coins += 5000;
    u.items.potechi += 10;
    u.items.elixir += 10;
    u.items.switch5 += 10;
    u.unlockedBgs = Object.keys(BG_THEMES);
    u.unlockedAccs = Object.keys(ACCESSORIES);
    checkTrophies(u, true);
    saveAllAccounts();
    playSE('levelup');
    refreshAllUI();
    document.getElementById('promo-code-input').value = '';
    showToast('👑 開発者コード適用！コイン5000＆全背景・全装備解放！');
    return;
  }

  if (raw === u.inviteCode) {
    showToast('⚠️ 自分の招待コードは入力できません');
    return;
  }
  if (u.redeemedCodes.includes(raw)) {
    showToast('⚠️ このコードは既に使用済みです');
    return;
  }
  if (raw.startsWith('QP-') && raw.length === 7) {
    u.redeemedCodes.push(raw);
    u.coins += 300;
    u.items.elixir += 1;
    checkTrophies(u, true);
    saveAllAccounts();
    playSE('buy');
    refreshAllUI();
    document.getElementById('promo-code-input').value = '';
    showToast('🎁 友達招待ボーナス！ 🪙+300 & 🧪幻の薬×1 獲得！');
  } else {
    showToast('❌ 無効なコードです');
  }
}

function switchRoute(route) {
  const u = getCurrentUser();
  if (!u) return;
  u.route = route;
  saveAllAccounts();
  playSE('click');
  refreshAllUI();
  showToast('🔄 育成ルートを切り替えました！');
}

function loadCustomCharForm() {
  const u = getCurrentUser();
  if (!u || !u.customChar) return;
  const c = u.customChar;
  document.getElementById('cust-route-name').value = c.routeName || '';
  document.getElementById('cust-emoji').value = c.emoji || '🦊';
  document.getElementById('cust-color').value = c.color || '#10b981';
  document.getElementById('cust-s1').value = c.stages[0] || '';
  document.getElementById('cust-s2').value = c.stages[1] || '';
  document.getElementById('cust-s3').value = c.stages[2] || '';
  document.getElementById('cust-s4').value = c.stages[3] || '';
  document.getElementById('cust-quotes').value = (c.quotes || []).join(',');

  const prev = document.getElementById('cust-img-preview');
  prev.innerHTML = c.imageData
    ? `<img src="${c.imageData}" style="width:90px; height:90px; object-fit:cover; border-radius:50%; border:3px solid ${c.color};">`
    : '';
}

function handleCustomImageUpload(e) {
  const file = e.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = function(ev) {
    const u = getCurrentUser();
    if (!u) return;
    u.customChar.imageData = ev.target.result;
    saveAllAccounts();
    loadCustomCharForm();
    renderPartner();
    showToast('🖼️ オリジナル画像をセットしました！');
  };
  reader.readAsDataURL(file);
}

function clearCustomImage() {
  const u = getCurrentUser();
  if (!u) return;
  u.customChar.imageData = '';
  saveAllAccounts();
  loadCustomCharForm();
  renderPartner();
  showToast('🗑️ アップロード画像を削除しました');
}

function saveCustomCharacter(switchToCustom) {
  const u = getCurrentUser();
  if (!u) return;
  u.customChar.routeName = document.getElementById('cust-route-name').value.trim() || 'オリジナルルート';
  u.customChar.emoji = document.getElementById('cust-emoji').value.trim() || '🦊';
  u.customChar.color = document.getElementById('cust-color').value || '#10b981';
  u.customChar.stages = [
    document.getElementById('cust-s1').value.trim() || '第1形態',
    document.getElementById('cust-s2').value.trim() || '第2形態',
    document.getElementById('cust-s3').value.trim() || '第3形態',
    document.getElementById('cust-s4').value.trim() || '最終形態'
  ];
  const qRaw = document.getElementById('cust-quotes').value.trim();
  u.customChar.quotes = qRaw ? qRaw.split(',').map(s => s.trim()).filter(Boolean) : ['一緒に頑張ろう！'];
  if (switchToCustom) u.route = 'custom';
  saveAllAccounts();
  playSE('buy');
  refreshAllUI();
  showToast('🎨 オリジナルキャラクターを保存しました！');
}

function renderStats() {
  const u = getCurrentUser();
  if (!u) return;
  document.getElementById('stat-total-min').textContent = `${u.totalMinutes || 0}分`;
  document.getElementById('stat-total-quests').textContent = `${u.totalQuests || 0}件`;
  document.getElementById('stat-streak-rec').textContent = `${u.maxStreak || u.loginStreak || 1}日`;

  const chart = document.getElementById('weekly-chart');
  const days = [];
  let maxVal = 30;
  for (let i = 6; i >= 0; i--) {
    const d = new Date();
    d.setDate(d.getDate() - i);
    const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
    const val = u.weeklyLog[key] || 0;
    if (val > maxVal) maxVal = val;
    days.push({ label: `${d.getMonth() + 1}/${d.getDate()}`, val });
  }
  chart.innerHTML = days.map(d => {
    const h = Math.round((d.val / maxVal) * 100);
    return `
      <div class="bar-col">
        <div class="bar-val">${d.val}m</div>
        <div class="bar-fill" style="height:${h}%;"></div>
        <div class="bar-day">${d.label}</div>
      </div>
    `;
  }).join('');
}

function updateReminderBanner() {
  const u = getCurrentUser();
  const banner = document.getElementById('reminder-banner');
  if (!u || !u.quests || u.quests.length === 0) {
    banner.style.display = 'none';
    return;
  }
  banner.style.display = 'flex';
  document.getElementById('reminder-text').textContent =
    `⚠️ 未達成クエストが ${u.quests.length}件 残っています！（次: ${u.quests[0].title}）`;
}

function quickStartFirstPending() {
  const u = getCurrentUser();
  if (!u || u.quests.length === 0) return;
  selectAndStartQuest(u.quests[0].id);
}

function requestBrowserNotification() {
  if (!('Notification' in window)) {
    showToast('⚠️ このブラウザはデスクトップ通知に対応していません');
    return;
  }
  Notification.requestPermission().then(perm => {
    if (perm === 'granted') {
      showToast('🔔 定期リマインド通知をONにしました！');
      new Notification('✨ Quest & Partner DX', {
        body: '未達成クエストがあると定期的にお知らせします！'
      });
    } else {
      showToast('⚠️ 通知がブロックされています');
    }
  });
}

function startReminderLoop() {
  if (reminderTimer) clearInterval(reminderTimer);
  reminderTimer = setInterval(() => {
    const u = getCurrentUser();
    if (!u || timerInterval || u.quests.length === 0) return;
    if ('Notification' in window && Notification.permission === 'granted') {
      new Notification('✨ Quest & Partner DX リマインド', {
        body: `未達成クエスト「${u.quests[0].title}」がまだ残っています！`
      });
    }
  }, 30 * 60 * 1000);
}

function switchTab(tabName, btnEl) {
  document.querySelectorAll('.tab-view').forEach(el => el.classList.remove('active'));
  document.querySelectorAll('.nav-btn').forEach(el => el.classList.remove('active'));
  document.getElementById('tab-' + tabName).classList.add('active');
  if (btnEl) btnEl.classList.add('active');
  playSE('click');
}

function refreshAllUI() {
  const u = getCurrentUser();
  if (!u) return;
  const emoji = u.route === 'custom' ? (u.customChar.emoji || '🦊') : ROUTES[u.route].emoji;
  const eqObj = TROPHIES.find(t => t.id === u.equippedTitle) || TROPHIES[0];

  document.getElementById('hdr-avatar-mini').textContent = emoji;
  document.getElementById('hdr-username').textContent = u.name;
  document.getElementById('hdr-equipped-title').textContent = `${eqObj.icon} ${eqObj.title}`;
  document.getElementById('hdr-streak').textContent = u.loginStreak || 1;
  document.getElementById('hdr-coins').textContent = u.coins;
  document.getElementById('my-invite-code').textContent = u.inviteCode;
  const setStreakEl = document.getElementById('set-streak-info');
  if (setStreakEl) setStreakEl.textContent = `${u.loginStreak || 1}日（最高: ${u.maxStreak || 1}日）`;

  currentBgTheme = u.activeBg || 'forest';
  renderPartner();
  renderQuests();
  renderHistoryChips();
  renderWardrobe();
  renderShopLists();
  renderVouchers();
  renderFriends();
  renderRanking();
  renderZukanAndTrophies();
  renderStats();
  updateReminderBanner();
  updateAudioButtonsUI();
  updateVisualTimerRender();
  loadCustomCharForm();
}

function showToast(msg) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 2700);
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}

window.onload = function() {
  initBgCanvas();
  initVisualTimerSVG();
  loadStorage();
  updateAudioButtonsUI();
  updateQuestRewardPreview();
  renderAccountList();
};
</script>
</body>
</html>
'''

with open("quest_partner.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Saved quest_partner.html successfully.")