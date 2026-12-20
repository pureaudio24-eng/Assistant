<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>LYRA | ASSISTANT</title>
  <script src="https://telegram.org/js/telegram-web-app.js"></script>
  <style>
    :root {
      --bg: #0d0f14;
      --card: rgba(20, 24, 34, 0.92);
      --border: rgba(255, 255, 255, 0.08);
      --text: #ffffff;
      --muted: #94a3b8;
      --cyan: #00e5ff;
      --red: #ff3b5c;
      --green: #10b981;
      --gold: #f5b942;
      --gold-soft: #fde68a;
      --offline: #ef4444;
      --unknown: #64748b;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      -webkit-tap-highlight-color: transparent;
    }

    html, body {
      min-height: 100%;
      background-color: var(--bg);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, sans-serif;
    }

    body {
      background-image:
        linear-gradient(rgba(255, 255, 255, 0.028) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, 0.028) 1px, transparent 1px);
      background-size: 28px 28px;
      padding-bottom: 84px;
    }

    button, input { font-family: inherit; }

    .app {
      max-width: 440px;
      margin: 0 auto;
      min-height: 100vh;
    }

    /* Компактна шапка */
    .topbar {
      position: sticky;
      top: 0;
      z-index: 30;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 8px 14px;
      background: rgba(13, 15, 20, 0.88);
      backdrop-filter: blur(14px);
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    }

    .top-status {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      font-size: 12.5px;
      font-weight: 600;
      color: #94a3b8;
    }

    .top-status.online { color: #34d399; }
    .top-status.partial { color: var(--gold); }
    .top-status.offline { color: #f87171; }

    .status-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      flex-shrink: 0;
      background: var(--unknown);
    }

    .status-dot.online {
      background: var(--green);
      box-shadow: 0 0 8px rgba(16, 185, 129, 0.85);
    }

    .status-dot.offline {
      background: var(--offline);
      box-shadow: 0 0 8px rgba(239, 68, 68, 0.75);
    }

    .status-dot.partial,
    .status-dot.paused {
      background: var(--gold);
      box-shadow: 0 0 8px rgba(245, 185, 66, 0.75);
    }

    .icon-btn {
      width: 32px;
      height: 32px;
      border-radius: 10px;
      border: 1px solid transparent;
      background: rgba(255, 255, 255, 0.05);
      color: #fff;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: transform 0.15s, border-color 0.2s;
    }

    .icon-btn:active {
      transform: scale(0.92);
      border-color: rgba(0, 229, 255, 0.4);
    }

    .icon-btn.spinning svg { animation: spin 0.8s linear infinite; }
    @keyframes spin { to { transform: rotate(360deg); } }

    /* Верхній банер */
    .banner-wrap {
      position: relative;
      width: 100%;
      height: 205px;
      overflow: hidden;
      background: radial-gradient(circle at 50% 45%, rgba(0, 229, 255, 0.12), #0d0f14 78%);
    }

    .banner-media {
      width: 100%;
      height: 100%;
      display: block;
      transform-origin: center center;
      transition: transform 0.15s ease-out;
    }

    .banner-dim {
      position: absolute;
      inset: 0;
      background: #0d0f14;
      opacity: 0;
      pointer-events: none;
    }

    .banner-fade {
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, rgba(13, 15, 20, 0) 64%, #0d0f14 100%);
      pointer-events: none;
    }

    .banner-edit-btn {
      position: absolute;
      top: 10px;
      right: 10px;
      z-index: 10;
      display: none;
      align-items: center;
      gap: 6px;
      padding: 6px 10px;
      border-radius: 999px;
      border: 1px solid rgba(255, 255, 255, 0.2);
      background: rgba(13, 15, 20, 0.72);
      backdrop-filter: blur(8px);
      color: #fff;
      font-size: 11px;
      font-weight: 600;
      cursor: pointer;
    }

    /* Контент */
    .content {
      position: relative;
      z-index: 5;
      padding: 4px 14px 10px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .tab-panel {
      display: none;
      flex-direction: column;
      gap: 12px;
    }

    .tab-panel.active { display: flex; }

    .section-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 2px 2px 0;
    }

    .section-title {
      font-size: 12px;
      font-weight: 700;
      color: #cbd5e1;
      letter-spacing: 0.7px;
      text-transform: uppercase;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .gold-star {
      color: var(--gold);
      display: inline-flex;
      align-items: center;
      filter: drop-shadow(0 0 6px rgba(245, 185, 66, 0.45));
    }

    .live-badge {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-size: 11.5px;
      font-weight: 600;
      color: #cbd5e1;
    }

    /* КАБІНЕТ ВЛАСНИКА */
    .owner-card {
      padding: 13px 14px;
      border-radius: 16px;
      border: 1px solid rgba(255, 255, 255, 0.09);
      background: linear-gradient(180deg, rgba(22, 27, 40, 0.96), rgba(15, 19, 29, 0.98));
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .owner-left {
      display: flex;
      align-items: center;
      gap: 12px;
      min-width: 0;
    }

    .owner-avatar {
      position: relative;
      width: 52px;
      height: 52px;
      border-radius: 50%;
      flex-shrink: 0;
      border: 2px solid var(--cyan);
      background: linear-gradient(135deg, rgba(0, 229, 255, 0.18), rgba(139, 92, 246, 0.22));
      box-shadow: 0 0 16px rgba(0, 229, 255, 0.28);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 17px;
      font-weight: 800;
      color: #fff;
      overflow: hidden;
    }

    .owner-avatar img {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      border-radius: 50%;
    }

    .owner-info { min-width: 0; }

    .owner-name {
      font-size: 16px;
      font-weight: 800;
      color: #fff;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .owner-meta {
      font-size: 11.5px;
      color: var(--muted);
      margin-top: 2px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .owner-role {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 11px;
      color: #34d399;
      margin-top: 4px;
      font-weight: 600;
    }

    .root-badge {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 5px 9px;
      border-radius: 999px;
      border: 1px solid rgba(245, 185, 66, 0.45);
      background: rgba(245, 185, 66, 0.12);
      color: var(--gold-soft);
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 0.4px;
      white-space: nowrap;
      flex-shrink: 0;
      align-self: flex-start;
    }

    .kpi-grid-3 {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 8px;
    }

    .kpi-mini {
      padding: 10px 9px;
      border-radius: 13px;
      border: 1px solid var(--border);
      background: var(--card);
      display: flex;
      flex-direction: column;
      gap: 3px;
    }

    .kpi-mini-val {
      font-size: 12px;
      font-weight: 800;
      color: #fff;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .kpi-mini-sub {
      font-size: 10.5px;
      color: var(--muted);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .quick-actions {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 8px;
    }

    .qa-btn {
      padding: 11px 8px;
      border-radius: 999px;
      border: 1px solid rgba(255, 255, 255, 0.14);
      background: rgba(18, 22, 33, 0.94);
      color: #fff;
      font-size: 12px;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      cursor: pointer;
      transition: transform 0.14s, box-shadow 0.2s;
    }

    .qa-btn:active { transform: scale(0.96); }

    .qa-btn.qa-pink {
      border-color: rgba(255, 59, 92, 0.55);
      box-shadow: inset 0 0 14px rgba(255, 59, 92, 0.12);
    }

    .qa-btn.qa-cyan {
      border-color: rgba(0, 229, 255, 0.55);
      box-shadow: inset 0 0 14px rgba(0, 229, 255, 0.12);
    }

    .qa-btn.qa-gold {
      border-color: rgba(245, 185, 66, 0.6);
      box-shadow: inset 0 0 14px rgba(245, 185, 66, 0.12);
    }

    /* Порожні стани */
    .empty-state {
      padding: 28px 16px;
      border-radius: 15px;
      border: 1px dashed rgba(255, 255, 255, 0.14);
      background: rgba(20, 24, 34, 0.6);
      text-align: center;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 7px;
    }

    .empty-state-icon {
      width: 40px;
      height: 40px;
      border-radius: 12px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(255, 255, 255, 0.08);
      display: flex;
      align-items: center;
      justify-content: center;
      color: #94a3b8;
    }

    .empty-state-title {
      font-size: 13.5px;
      font-weight: 700;
      color: #e2e8f0;
    }

    .empty-state-sub {
      font-size: 12px;
      color: var(--muted);
      line-height: 1.45;
      max-width: 280px;
    }

    /* АНАЛІТИКА ТА СТАТИСТИКА */
    .analytics-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .back-pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 6px 11px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--card);
      color: #e2e8f0;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }

    .kpi-big-card {
      padding: 12px 10px;
      border-radius: 15px;
      border: 1px solid var(--border);
      background: var(--card);
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .kpi-big-icon {
      color: #94a3b8;
      display: inline-flex;
    }

    .kpi-big-label {
      font-size: 10.5px;
      color: var(--muted);
    }

    .kpi-big-val {
      font-size: 17px;
      font-weight: 800;
      color: #fff;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }

    .kpi-big-sub {
      font-size: 10.5px;
      color: #94a3b8;
      font-weight: 600;
    }

    .chart-bot-card {
      padding: 12px 13px;
      border-radius: 15px;
      border: 1px solid var(--border);
      background: var(--card);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .chart-bot-left {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }

    .chart-bot-meta {
      font-size: 12px;
      color: #94a3b8;
      margin-top: 2px;
    }

    .sparkline-box {
      width: 112px;
      flex-shrink: 0;
      display: flex;
      flex-direction: column;
      align-items: flex-end;
    }

    .sparkline-days {
      font-size: 9px;
      color: #64748b;
      margin-top: 2px;
    }

    .features-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }

    .feature-pill {
      padding: 10px 11px;
      border-radius: 12px;
      border: 1px solid var(--border);
      background: var(--card);
      font-size: 12px;
      font-weight: 600;
      color: #cbd5e1;
      display: flex;
      align-items: center;
      gap: 7px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    /* Фільтри */
    .filter-row {
      display: flex;
      gap: 6px;
      overflow-x: auto;
      padding-bottom: 2px;
      scrollbar-width: none;
    }

    .filter-row::-webkit-scrollbar { display: none; }

    .chip {
      padding: 6px 10px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--card);
      color: #cbd5e1;
      font-size: 11.5px;
      font-weight: 600;
      white-space: nowrap;
      cursor: pointer;
    }

    .chip.active {
      color: #fff;
      border-color: rgba(0, 229, 255, 0.55);
      background: rgba(0, 229, 255, 0.13);
    }

    .chip.gold-active {
      color: var(--gold-soft);
      border-color: var(--gold);
      background: rgba(245, 185, 66, 0.16);
      box-shadow: 0 0 12px rgba(245, 185, 66, 0.18);
    }

    /* Вкладка Боти */
    .bots-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .bot-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 11px 12px;
      border-radius: 14px;
      border: 1px solid var(--border);
      background: var(--card);
      cursor: pointer;
      transition: transform 0.14s, opacity 0.2s, border-color 0.2s;
    }

    .bot-row:active { transform: scale(0.98); }
    .bot-row.is-offline { opacity: 0.6; border-color: rgba(239, 68, 68, 0.28); }
    .bot-row.is-paused { opacity: 0.82; border-color: rgba(245, 185, 66, 0.32); }

    .bot-row-left {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }

    .bot-avatar {
      position: relative;
      overflow: hidden;
      width: 38px;
      height: 38px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 10.5px;
      font-weight: 800;
      letter-spacing: 0.4px;
      flex-shrink: 0;
      background: rgba(255, 255, 255, 0.05);
      border: 1.5px solid var(--bot-color, #38bdf8);
      color: #fff;
      box-shadow: 0 0 12px color-mix(in srgb, var(--bot-color, #38bdf8) 38%, transparent);
    }

    .avatar-img {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      border-radius: 50%;
      display: block;
    }

    .bot-info { min-width: 0; flex: 1; }

    .bot-name {
      font-size: 13px;
      font-weight: 700;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      margin-bottom: 2px;
    }

    .bot-key {
      font-size: 11px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      color: #64748b;
    }

    .status-pill {
      padding: 4px 9px;
      border-radius: 999px;
      font-size: 10.5px;
      font-weight: 700;
      letter-spacing: 0.3px;
      white-space: nowrap;
      border: 1px solid transparent;
    }

    .status-pill.online {
      color: #34d399;
      background: rgba(16, 185, 129, 0.14);
      border-color: rgba(16, 185, 129, 0.35);
    }

    .status-pill.paused {
      color: var(--gold-soft);
      background: rgba(245, 185, 66, 0.14);
      border-color: rgba(245, 185, 66, 0.4);
    }

    .status-pill.offline {
      color: #f87171;
      background: rgba(239, 68, 68, 0.14);
      border-color: rgba(239, 68, 68, 0.35);
    }

    /* Повзунок керування роботою бота */
    .control-card {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding: 13px 14px;
      border-radius: 14px;
      border: 1px solid rgba(255, 255, 255, 0.1);
      background: linear-gradient(180deg, rgba(25, 30, 44, 0.95), rgba(16, 20, 30, 0.98));
    }

    .control-title { font-size: 14px; font-weight: 700; color: #fff; margin-bottom: 3px; }
    .control-sub { font-size: 12px; font-weight: 500; color: var(--muted); }
    .control-sub.is-on { color: #34d399; }
    .control-sub.is-off { color: var(--gold-soft); }

    .switch {
      position: relative;
      display: inline-block;
      width: 50px;
      height: 28px;
      flex-shrink: 0;
    }

    .switch input { opacity: 0; width: 0; height: 0; }

    .switch-slider {
      position: absolute;
      inset: 0;
      cursor: pointer;
      border-radius: 999px;
      background: rgba(100, 116, 139, 0.38);
      border: 1px solid rgba(255, 255, 255, 0.14);
      transition: background 0.22s, border-color 0.22s, box-shadow 0.22s;
    }

    .switch-slider::before {
      content: "";
      position: absolute;
      width: 22px;
      height: 22px;
      left: 2px;
      top: 2px;
      border-radius: 50%;
      background: #ffffff;
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.35);
      transition: transform 0.22s;
    }

    .switch input:checked + .switch-slider {
      background: #10b981;
      border-color: rgba(52, 211, 153, 0.7);
      box-shadow: 0 0 14px rgba(16, 185, 129, 0.45);
    }

    .switch input:checked + .switch-slider::before { transform: translateX(22px); }
    .switch input:disabled + .switch-slider { opacity: 0.55; cursor: wait; }

    /* Вкладка Гаманець */
    .wallet-balance-card {
      position: relative;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding: 15px 16px;
      border-radius: 16px;
      border: 1px solid rgba(245, 185, 66, 0.45);
      background: linear-gradient(
        135deg,
        rgba(245, 185, 66, 0.12) 0%,
        rgba(22, 24, 34, 0.95) 55%,
        rgba(245, 185, 66, 0.08) 100%
      );
      box-shadow: 0 0 24px rgba(245, 185, 66, 0.08), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    }

    .wallet-bal-label {
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.6px;
      color: #cbd5e1;
      text-transform: uppercase;
      margin-bottom: 5px;
    }

    .wallet-bal-amount {
      font-size: 28px;
      font-weight: 800;
      letter-spacing: 0.2px;
      line-height: 1.1;
      display: flex;
      align-items: center;
      gap: 6px;
      margin-bottom: 6px;
    }

    .wallet-bal-today {
      font-size: 12.5px;
      color: #cbd5e1;
      display: flex;
      align-items: center;
      gap: 4px;
    }

    .today-plus { color: #34d399; font-weight: 700; }

    .withdraw-btn {
      padding: 9px 18px;
      border-radius: 999px;
      border: 1px solid rgba(245, 185, 66, 0.6);
      background: rgba(245, 185, 66, 0.14);
      color: var(--gold-soft);
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      white-space: nowrap;
      transition: transform 0.14s, background 0.2s;
    }

    .withdraw-btn:active { transform: scale(0.95); background: rgba(245, 185, 66, 0.24); }

    .wallet-groups { display: flex; flex-direction: column; gap: 10px; }

    .wallet-group-card {
      border-radius: 15px;
      border: 1px solid rgba(255, 255, 255, 0.09);
      background: linear-gradient(180deg, rgba(22, 26, 38, 0.94), rgba(15, 18, 27, 0.98));
      overflow: hidden;
    }

    .wallet-group-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 11px 13px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    }

    .wallet-group-bot { display: flex; align-items: center; gap: 9px; min-width: 0; }

    .wallet-bot-badge {
      position: relative;
      overflow: hidden;
      width: 28px;
      height: 28px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 9px;
      font-weight: 800;
      background: rgba(255, 255, 255, 0.05);
      border: 1.5px solid var(--bot-color, #38bdf8);
      color: #fff;
      flex-shrink: 0;
      box-shadow: 0 0 10px color-mix(in srgb, var(--bot-color, #38bdf8) 40%, transparent);
    }

    .wallet-group-name {
      font-size: 13.5px;
      font-weight: 700;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .wallet-group-meta {
      font-size: 12px;
      color: var(--muted);
      white-space: nowrap;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }

    .wallet-group-sum { color: var(--gold); font-weight: 700; }

    .tx-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 10px 13px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.045);
    }

    .tx-row:last-child { border-bottom: none; }
    .tx-left { display: flex; align-items: center; gap: 10px; min-width: 0; }

    .tx-avatar {
      position: relative;
      overflow: hidden;
      width: 34px;
      height: 34px;
      border-radius: 50%;
      flex-shrink: 0;
      background: linear-gradient(135deg, rgba(56, 189, 248, 0.25), rgba(139, 92, 246, 0.25));
      border: 1px solid rgba(255, 255, 255, 0.14);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      font-weight: 700;
      color: #e2e8f0;
    }

    .tx-user-name {
      font-size: 13px;
      font-weight: 600;
      color: #93c5fd;
      text-decoration: underline;
      text-decoration-color: rgba(147, 197, 253, 0.45);
      text-underline-offset: 2px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      margin-bottom: 2px;
    }

    .tx-user-id {
      font-size: 11px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      color: #94a3b8;
    }

    .tx-right { display: flex; align-items: center; gap: 10px; flex-shrink: 0; font-size: 12px; }
    .tx-amount { color: var(--gold); font-weight: 700; white-space: nowrap; }
    .tx-cat { color: #cbd5e1; white-space: nowrap; }
    .tx-time { color: var(--muted); font-size: 11.5px; min-width: 34px; text-align: right; }

    /* Картки Налаштувань */
    .panel-card {
      padding: 14px;
      border-radius: 16px;
      border: 1px solid var(--border);
      background: var(--card);
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .panel-card h2 { font-size: 14px; font-weight: 700; }
    .panel-text { font-size: 12px; color: var(--muted); line-height: 1.45; }

    .profile-meta {
      font-size: 11px;
      font-weight: 700;
      color: #cbd5e1;
      white-space: nowrap;
      padding: 4px 8px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.06);
    }

    .empty-slot {
      padding: 10px 12px;
      border-radius: 11px;
      border: 1px dashed rgba(255, 255, 255, 0.14);
      font-size: 11.5px;
      color: var(--muted);
      text-align: center;
    }

    .field-label { font-size: 11.5px; font-weight: 600; color: #cbd5e1; margin-bottom: 4px; display: block; }

    .text-input {
      width: 100%;
      padding: 10px 12px;
      border-radius: 11px;
      border: 1px solid rgba(255, 255, 255, 0.12);
      background: #0d1018;
      color: #fff;
      font-size: 12.5px;
      outline: none;
    }

    .text-input:focus { border-color: rgba(0, 229, 255, 0.55); }

    .btn-row { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }

    .btn {
      padding: 10px 12px;
      border-radius: 11px;
      border: 1px solid var(--border);
      background: rgba(255, 255, 255, 0.06);
      color: #fff;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
    }

    .btn:active { transform: scale(0.97); }
    .btn-accent { border-color: rgba(0, 229, 255, 0.55); background: linear-gradient(90deg, rgba(0, 229, 255, 0.22), rgba(255, 59, 92, 0.24)); }
    .btn-gold { border-color: rgba(245, 185, 66, 0.5); background: rgba(245, 185, 66, 0.14); color: var(--gold-soft); }
    .btn-danger { border-color: rgba(239, 68, 68, 0.35); background: rgba(239, 68, 68, 0.12); color: #fca5a5; }

    .diag-box {
      padding: 10px 12px;
      border-radius: 11px;
      background: #0b0e15;
      border: 1px solid rgba(255, 255, 255, 0.06);
      font-size: 11.5px;
      line-height: 1.55;
      color: #cbd5e1;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      word-break: break-word;
    }

    .warn-box {
      padding: 9px 11px;
      border-radius: 10px;
      background: rgba(245, 185, 66, 0.12);
      border: 1px solid rgba(245, 185, 66, 0.35);
      color: #fde68a;
      font-size: 11.5px;
      line-height: 1.4;
      display: none;
    }

    /* Нижня навігація (5 вкладок) */
    .bottom-nav {
      position: fixed;
      bottom: 0;
      left: 50%;
      transform: translateX(-50%);
      width: 100%;
      max-width: 440px;
      display: grid;
      grid-template-columns: repeat(5, minmax(0, 1fr));
      padding: 0 2px calc(10px + env(safe-area-inset-bottom));
      background: rgba(13, 16, 23, 0.96);
      backdrop-filter: blur(16px);
      border-top: 1px solid var(--border);
      z-index: 40;
    }

    .nav-btn {
      position: relative;
      background: none;
      border: none;
      color: var(--muted);
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 4px;
      padding: 9px 1px 2px;
      font-size: 9.2px;
      letter-spacing: -0.2px;
      font-weight: 600;
      white-space: nowrap;
      cursor: pointer;
    }

    .nav-btn svg { width: 21px; height: 21px; }
    .nav-btn.active { color: var(--red); }

    .nav-btn.active::before {
      content: "";
      position: absolute;
      top: 0;
      left: 16%;
      right: 16%;
      height: 2px;
      border-radius: 0 0 4px 4px;
      background: var(--red);
    }

    .nav-btn[data-tab="wallet"].active {
      color: var(--gold);
      background: radial-gradient(circle at 50% 0%, rgba(245, 185, 66, 0.22), transparent 72%);
    }

    .nav-btn[data-tab="wallet"].active::before {
      background: var(--gold);
      box-shadow: 0 0 10px rgba(245, 185, 66, 0.9);
    }

    /* Bottom Sheet */
    .sheet-backdrop {
      position: fixed;
      inset: 0;
      z-index: 60;
      background: rgba(5, 7, 11, 0.72);
      backdrop-filter: blur(4px);
      display: none;
      align-items: flex-end;
      justify-content: center;
    }

    .sheet-backdrop.open { display: flex; }

    .sheet {
      width: 100%;
      max-width: 440px;
      max-height: 88vh;
      overflow-y: auto;
      padding: 10px 16px calc(20px + env(safe-area-inset-bottom));
      border-radius: 22px 22px 0 0;
      background: #131722;
      border-top: 1px solid rgba(255, 255, 255, 0.14);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .sheet-handle {
      width: 40px;
      height: 4px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.22);
      margin: 0 auto 2px;
    }

    .sheet-header { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
    .sheet-title { font-size: 15px; font-weight: 700; }

    .editor-preview {
      position: relative;
      width: 100%;
      height: 205px;
      border-radius: 14px;
      overflow: hidden;
      border: 1px solid rgba(255, 255, 255, 0.14);
      background: radial-gradient(circle at 50% 45%, rgba(0, 229, 255, 0.12), #0d0f14 78%);
    }

    .slider-row { display: flex; flex-direction: column; gap: 4px; }
    .slider-head { display: flex; justify-content: space-between; font-size: 11.5px; color: #cbd5e1; }
    input[type="range"] { width: 100%; accent-color: var(--cyan); }

    .toast {
      position: fixed;
      left: 50%;
      bottom: 86px;
      transform: translateX(-50%) translateY(16px);
      z-index: 80;
      padding: 8px 14px;
      border-radius: 999px;
      background: rgba(15, 20, 30, 0.96);
      border: 1px solid rgba(0, 229, 255, 0.45);
      color: #fff;
      font-size: 12px;
      font-weight: 600;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.2s, transform 0.2s;
      white-space: nowrap;
    }

    .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }
  </style>
</head>
<body>
  <div class="app">
    <header class="topbar">
      <div class="top-status online" id="topStatus">
        <span class="status-dot online" id="topStatusDot"></span>
        <span id="topStatusText">online</span>
      </div>
      <button class="icon-btn" id="refreshBtn" onclick="refreshStatuses(true)" aria-label="Оновити">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M21 12a9 9 0 1 1-2.64-6.36" />
          <path d="M21 3v6h-6" />
        </svg>
      </button>
    </header>

    <!-- Верхній банер -->
    <div class="banner-wrap" id="mainBannerWrap">
      <img id="mainBannerImg" class="banner-media" alt="LYRA | ASSISTANT" />
      <svg id="mainBannerFallback" class="banner-media" viewBox="0 0 1280 720" preserveAspectRatio="xMidYMid meet" style="display:none;" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <radialGradient id="gLeft" cx="15%" cy="30%" r="55%">
            <stop offset="0%" stop-color="#00e5ff" stop-opacity="0.28"/>
            <stop offset="100%" stop-color="#0d0f14" stop-opacity="0"/>
          </radialGradient>
          <radialGradient id="gRight" cx="85%" cy="65%" r="55%">
            <stop offset="0%" stop-color="#ff3b5c" stop-opacity="0.30"/>
            <stop offset="100%" stop-color="#0d0f14" stop-opacity="0"/>
          </radialGradient>
          <pattern id="bgGrid" width="44" height="44" patternUnits="userSpaceOnUse">
            <path d="M 44 0 L 0 0 0 44" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="1"/>
          </pattern>
        </defs>
        <rect width="1280" height="720" fill="#0b1019"/>
        <rect width="1280" height="720" fill="url(#gLeft)"/>
        <rect width="1280" height="720" fill="url(#gRight)"/>
        <rect width="1280" height="720" fill="url(#bgGrid)"/>
        <circle cx="640" cy="360" r="185" fill="rgba(11,16,25,0.65)" stroke="#00e5ff" stroke-opacity="0.35" stroke-width="3"/>
        <path d="M 505 235 A 185 185 0 0 0 505 485" fill="none" stroke="#ff3b5c" stroke-width="8" stroke-linecap="round" opacity="0.9"/>
        <path d="M 775 235 A 185 185 0 0 1 775 485" fill="none" stroke="#00e5ff" stroke-width="8" stroke-linecap="round" opacity="0.9"/>
        <text x="640" y="378" text-anchor="middle" fill="#ffffff" font-family="Segoe UI, Arial, sans-serif" font-size="44" font-weight="800" letter-spacing="1.5">LYRA | ASSISTANT</text>
        <text x="640" y="420" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI, Arial, sans-serif" font-size="22" font-weight="600" letter-spacing="3">ЦЕНТР КЕРУВАННЯ</text>
      </svg>
      <div class="banner-dim" id="mainBannerDim"></div>
      <div class="banner-fade"></div>
      <button class="banner-edit-btn" id="editBannerBtn" onclick="openBannerEditor()">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <path d="M12 20h9"/>
          <path d="M16.5 3.5a2.12 2.12 0 1 1 3 3L7 19l-4 1 1-4Z"/>
        </svg>
        <span>Змінити фон</span>
      </button>
    </div>

    <main class="content">
      <!-- 1. ГОЛОВНА -->
      <section class="tab-panel active" id="tab-home">
        <div class="section-head">
          <span class="section-title">Кабінет власника</span>
        </div>

        <div class="owner-card">
          <div class="owner-left">
            <div class="owner-avatar">
              <span id="ownerInitials">LY</span>
              <img id="ownerAvatarImg" style="display:none;" alt="Аватар" />
            </div>
            <div class="owner-info">
              <div class="owner-name" id="ownerName">Власник</div>
              <div class="owner-meta" id="ownerMeta">@username • ID: 27</div>
              <div class="owner-role">
                <span class="status-dot online" style="width:6px;height:6px;"></span>
                <span>Головний адміністратор • Онлайн</span>
              </div>
            </div>
          </div>
          <span class="root-badge">
            <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor">
              <path d="M3 18h18v2H3v-2Zm0-2L2 7l5.5 4L12 4l4.5 7L22 7l-1 9H3Z"/>
            </svg>
            <span>ROOT / ТВОРЕЦЬ</span>
          </span>
        </div>

        <div class="kpi-grid-3">
          <div class="kpi-mini">
            <div class="kpi-mini-val">
              <span>Дохід:</span>
              <span id="homeTodayStars">+0</span>
              <span class="gold-star">
                <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>
              </span>
            </div>
            <div class="kpi-mini-sub">Дохід за сьогодні</div>
          </div>
          <div class="kpi-mini">
            <div class="kpi-mini-val">Швидкість: 0 мс</div>
            <div class="kpi-mini-sub">Аптайм 100%</div>
          </div>
          <div class="kpi-mini">
            <div class="kpi-mini-val">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#34d399" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
              <span>Захист: On</span>
            </div>
            <div class="kpi-mini-sub">Антифлуд активний</div>
          </div>
        </div>

        <div class="section-head">
          <span class="section-title">Швидкі дії</span>
        </div>

        <div class="quick-actions">
          <button class="qa-btn qa-pink" onclick="showToast('Розсилка поки в розробці')">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#ff3b5c" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M3 11v2a1 1 0 0 0 1 1h2l4 4V6L6 10H4a1 1 0 0 0-1 1z"/>
              <path d="M15.5 8.5a5 5 0 0 1 0 7"/>
              <path d="M18.5 5.5a9 9 0 0 1 0 13"/>
            </svg>
            <span>Розсилка</span>
          </button>
          <button class="qa-btn qa-cyan" onclick="switchTab('analytics')">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#00e5ff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M3 3v18h18"/>
              <path d="M7 15l4-4 3 3 5-6"/>
            </svg>
            <span>Статистика</span>
          </button>
          <button class="qa-btn qa-gold" onclick="showToast('Розділ Преміум поки в розробці')">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor" style="color:#f5b942;">
              <path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/>
            </svg>
            <span>Преміум</span>
          </button>
        </div>

        <div class="filter-row" id="homeFilterRow"></div>

        <div class="section-head">
          <span class="section-title" id="homeListTitle">Топ чати</span>
        </div>
        <div id="homeListContainer"></div>
      </section>

      <!-- 1.5. АНАЛІТИКА ТА СТАТИСТИКА -->
      <section class="tab-panel" id="tab-analytics">
        <div class="analytics-head">
          <button class="back-pill" onclick="switchTab('home')">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 18l-6-6 6-6"/></svg>
            <span>Назад</span>
          </button>
          <span class="section-title">Аналітика та статистика</span>
        </div>

        <div class="filter-row" id="analyticsPeriodRow"></div>

        <div class="kpi-grid-3">
          <div class="kpi-big-card">
            <span class="kpi-big-icon">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
            </span>
            <span class="kpi-big-label">Нові користувачі</span>
            <span class="kpi-big-val">0</span>
            <span class="kpi-big-sub">0% за період</span>
          </div>
          <div class="kpi-big-card">
            <span class="kpi-big-icon">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
            </span>
            <span class="kpi-big-label">Нові чати</span>
            <span class="kpi-big-val">0 груп</span>
            <span class="kpi-big-sub">Всього 0 чатів</span>
          </div>
          <div class="kpi-big-card">
            <span class="kpi-big-icon" style="color:var(--gold);">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>
            </span>
            <span class="kpi-big-label">Дохід (Stars)</span>
            <span class="kpi-big-val"><span id="anStarsVal">0</span></span>
            <span class="kpi-big-sub" id="anStarsTotal">0 всього</span>
          </div>
        </div>

        <div class="section-head">
          <span class="section-title" id="anChartsTitle">Графіки по ботах (7 днів)</span>
        </div>
        <div class="bots-list" id="analyticsBotsCharts"></div>

        <div class="section-head">
          <span class="section-title">Топ функцій за сьогодні</span>
        </div>
        <div class="features-grid">
          <div class="feature-pill">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="2"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>
            <span>Shazam: 0 (0%)</span>
          </div>
          <div class="feature-pill">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#a78bfa" stroke-width="2"><path d="M5 8l6 6"/><path d="M4 14l6-6 2-3"/><path d="M2 5h12"/><path d="M7 2h1"/><path d="M22 22l-5-10-5 10"/><path d="M14 18h6"/></svg>
            <span>Переклад: 0 (0%)</span>
          </div>
          <div class="feature-pill">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#f5b942" stroke-width="2"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>
            <span>Битва: 0 (0%)</span>
          </div>
          <div class="feature-pill">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#34d399" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
            <span>Антифлуд: 0 (0%)</span>
          </div>
        </div>
      </section>

      <!-- 2. БОТИ (7) -->
      <section class="tab-panel" id="tab-bots">
        <div class="section-head">
          <span class="section-title">Моніторинг 7 ботів</span>
          <span class="live-badge" id="botsTabSummary">7 / 7 онлайн</span>
        </div>
        <div class="filter-row" id="botsFilterRow"></div>
        <div class="bots-list" id="botsFullList"></div>
      </section>

      <!-- 3. СПОВІЩЕННЯ -->
      <section class="tab-panel" id="tab-notifications">
        <div class="section-head">
          <span class="section-title">Сповіщення</span>
          <span class="profile-meta">0 нових</span>
        </div>
        <div class="empty-state">
          <div class="empty-state-icon">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/>
              <path d="M13.73 21a2 2 0 0 1-3.46 0"/>
            </svg>
          </div>
          <div class="empty-state-title">Поки немає сповіщень</div>
          <div class="empty-state-sub">Тут зʼявлятимуться важливі події ботів, нові оплати та системні попередження.</div>
        </div>
      </section>

      <!-- 4. ГАМАНЕЦЬ -->
      <section class="tab-panel" id="tab-wallet">
        <div class="section-head">
          <span class="section-title">
            <span>ГАМАНЕЦЬ • TELEGRAM STARS</span>
            <span class="gold-star">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>
            </span>
          </span>
        </div>

        <div class="wallet-balance-card">
          <div>
            <div class="wallet-bal-label">Баланс Telegram Stars</div>
            <div class="wallet-bal-amount">
              <span id="walletBalance">0</span>
              <span class="gold-star">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>
              </span>
            </div>
            <div class="wallet-bal-today">
              <span class="today-plus" id="walletToday">+0</span>
              <span class="gold-star">
                <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>
              </span>
              <span>сьогодні</span>
            </div>
          </div>
          <button class="withdraw-btn" onclick="openWithdrawSheet()">Вивести</button>
        </div>

        <div class="filter-row" id="walletFilterRow"></div>
        <div class="wallet-groups" id="walletGroups"></div>
      </section>

      <!-- 5. НАЛАШТУВАННЯ -->
      <section class="tab-panel" id="tab-settings">
        <div class="section-head">
          <span class="section-title">Підключення API</span>
        </div>

        <div class="panel-card">
          <h2>Адреса статусу та гаманця (/api/status)</h2>
          <p class="panel-text">
            Вкажи HTTPS-посилання на твій Python-сервер (<code>aiohttp</code>). Перевірка всіх 7 ботів і надходжень Stars іде кожні 15 секунд із таймаутом 6 с.
          </p>
          <div>
            <label class="field-label" for="apiUrlInput">HTTPS URL API</label>
            <input id="apiUrlInput" class="text-input" type="url" placeholder="https://example.trycloudflare.com/api/status" />
          </div>
          <div class="warn-box" id="httpWarnBox">
            Telegram Mini App працює через HTTPS, тому <code>http://</code> адреси заблокуються браузером. Потрібен HTTPS-тунель або домен.
          </div>
          <div class="btn-row">
            <button class="btn btn-accent" onclick="saveApiUrl()">Зберегти і перевірити</button>
            <button class="btn" onclick="refreshStatuses(true)">Оновити зараз</button>
          </div>
          <button class="btn btn-danger" onclick="clearApiUrl()">Очистити URL</button>
          <div class="diag-box" id="diagBox">Стан: локальний режим (усі боти активні)</div>
        </div>

        <div class="panel-card" id="settingsBannerCard" style="display:none;">
          <h2>Верхня обкладинка</h2>
          <p class="panel-text">Редагування банера доступне лише для власника (зберігається локально).</p>
          <button class="btn btn-accent" onclick="openBannerEditor()">Відкрити редактор фону</button>
        </div>
      </section>
    </main>
  </div>

  <!-- Нижня навігація: 5 вкладок -->
  <nav class="bottom-nav">
    <button class="nav-btn active" data-tab="home" onclick="switchTab('home')">
      <svg viewBox="0 0 24 24" fill="currentColor"><path d="M10 20v-6h4v6h5v-8h3L12 3 2 12h3v8z"/></svg>
      <span>Головна</span>
    </button>
    <button class="nav-btn" data-tab="bots" onclick="switchTab('bots')">
      <svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a2 2 0 0 1 2 2c0 .74-.4 1.39-1 1.73V7h1a7 7 0 0 1 7 7v1h1a1 1 0 1 1 0 2h-1v1a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3v-1H2a1 1 0 1 1 0-2h1v-1a7 7 0 0 1 7-7h1V5.73A2 2 0 0 1 12 2Zm-3 9a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3Zm6 0a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3Z"/></svg>
      <span>Боти (7)</span>
    </button>
    <button class="nav-btn" data-tab="notifications" onclick="switchTab('notifications')">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg>
      <span>Сповіщення</span>
    </button>
    <button class="nav-btn" data-tab="wallet" onclick="switchTab('wallet')">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
        <rect x="3" y="6" width="18" height="13" rx="3" fill="currentColor" fill-opacity="0.16"/>
        <path d="M5 6V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v1"/>
        <path d="M12 9.4l.85 1.72 1.9.28-1.38 1.34.33 1.9L12 13.75l-1.7.89.33-1.9-1.38-1.34 1.9-.28L12 9.4z" fill="currentColor" stroke="none"/>
      </svg>
      <span>Гаманець</span>
    </button>
    <button class="nav-btn" data-tab="settings" onclick="switchTab('settings')">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9c.26.6.77 1.02 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
      <span>Налаштування</span>
    </button>
  </nav>

  <!-- Модальне вікно -->
  <div class="sheet-backdrop" id="sheetBackdrop" onclick="if(event.target === this) closeSheet()">
    <div class="sheet" id="sheetContent"></div>
  </div>

  <div class="toast" id="toast"></div>

  <script>
    // =========================================================================
    // 1. БАЗОВІ НАЛАШТУВАННЯ
    // =========================================================================
    const OWNER_TG_ID = 9120382455;
    const OWNER_GAME_ID = 27;
    const DEFAULT_API_URL = '';
    const POLL_INTERVAL_MS = 15000;
    const FETCH_TIMEOUT_MS = 6000;

    const LS_API_KEY = 'lyra_assistant_api_url';
    const LS_BANNER_META_KEY = 'lyra_assistant_banner_meta';
    const IDB_NAME = 'lyra_assistant_db';
    const IDB_STORE = 'banner_store';
    const IDB_KEY = 'config';

    const BOTS = [
      { key: 'overdrive', name: 'LYRA | Overdrive', group: 'overdrive', color: '#ff3b5c', mono: 'OV' },
      { key: 'chat_manager', name: 'LYRA | Chat-manager', group: 'manager', color: '#38bdf8', mono: 'CM' },
      { key: 'emerald', name: 'LYRA | Emerald', group: 'manager', color: '#10b981', mono: 'EM' },
      { key: 'orbit', name: 'LYRA | Orbit', group: 'manager', color: '#3b82f6', mono: 'OR' },
      { key: 'glow', name: 'LYRA | Glow', group: 'manager', color: '#ec4899', mono: 'GL' },
      { key: 'spark', name: 'LYRA | Spark', group: 'manager', color: '#f5b942', mono: 'SP' },
      { key: 'cosmos', name: 'LYRA | Cosmos', group: 'manager', color: '#8b5cf6', mono: 'CS' }
    ];

    const DEFAULT_BANNER = {
      src: '',
      height: 205,
      fit: 'contain',
      scale: 100,
      posX: 50,
      posY: 50,
      dim: 0
    };

    const tg = window.Telegram?.WebApp;
    if (tg) {
      tg.ready();
      tg.expand();
      try {
        tg.setHeaderColor('#0d0f14');
        tg.setBackgroundColor('#0d0f14');
      } catch (_) {}
      tg.BackButton?.onClick(() => closeSheet());
    }

    const tgUser = tg?.initDataUnsafe?.user || null;
    const tgUserId = tgUser?.id ? Number(tgUser.id) : null;
    const canEditBanner = tgUserId ? tgUserId === OWNER_TG_ID : true;

    let avatarsVersion = '1';
    let bannerConfig = { ...DEFAULT_BANNER };
    let draftBanner = null;
    let homeFilter = 'top_chats';
    let analyticsPeriod = '7d';
    let botsFilter = 'all';
    let walletFilter = 'all';
    let sourceMode = 'local_active';
    let lastCheckTime = null;
    let lastError = '';
    let lastFormat = '—';
    let openDetailBotKey = null;

    // Усі 7 ботів активні за замовчуванням
    const botStates = Object.fromEntries(
      BOTS.map(b => [b.key, { status: 'online', enabled: true, lastSeen: null, ageSec: null, latencyMs: null }])
    );

    let walletState = {
      balance: 0,
      todayTotal: 0,
      transactions: []
    };

    // =========================================================================
    // 2. УТИЛІТИ
    // =========================================================================
    function escapeHtml(str) {
      return String(str ?? '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }

    function haptic(type = 'light') {
      try { tg?.HapticFeedback?.impactOccurred(type); } catch (_) {}
    }

    let toastTimer = null;
    function showToast(msg) {
      const el = document.getElementById('toast');
      el.textContent = msg;
      el.classList.add('show');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => el.classList.remove('show'), 2200);
    }

    function safeLSGet(key) { try { return localStorage.getItem(key); } catch (_) { return null; } }
    function safeLSSet(key, val) { try { localStorage.setItem(key, val); } catch (_) {} }
    function safeLSRemove(key) { try { localStorage.removeItem(key); } catch (_) {} }

    function getApiUrl() {
      const saved = (safeLSGet(LS_API_KEY) || '').trim();
      return saved || DEFAULT_API_URL.trim();
    }

    function resolveApiEndpoint(path) {
      const apiUrl = getApiUrl();
      if (!apiUrl) return '';
      try { return new URL(path, apiUrl).href; } catch (_) { return ''; }
    }

    function resolveApiAssetUrl(path) {
      if (!path) return '';
      if (/^https?:\/\//i.test(path) || path.startsWith('data:')) return path;
      return resolveApiEndpoint(path);
    }

    async function loadAvatarsVersion() {
      try {
        const res = await fetch(`./avatars/version.json?t=${Date.now()}`, { cache: 'no-store' });
        if (res.ok) {
          const data = await res.json();
          if (data?.version) avatarsVersion = String(data.version);
        }
      } catch (_) {}
    }

    function renderBotAvatarInner(bot) {
      const src = `./avatars/${bot.key}.jpg?v=${encodeURIComponent(avatarsVersion)}`;
      return `<span>${escapeHtml(bot.mono)}</span><img class="avatar-img" src="${escapeHtml(src)}" alt="" loading="lazy" onerror="this.style.display='none'" />`;
    }

    function getEffectiveStatus(info) {
      if (info.status === 'online' && info.enabled === false) return 'paused';
      return info.status;
    }

    function statusLabel(effectiveStatus) {
      if (effectiveStatus === 'online') return 'ОНЛАЙН';
      if (effectiveStatus === 'paused') return 'ПАУЗА';
      if (effectiveStatus === 'offline') return 'ОФЛАЙН';
      return 'ОНЛАЙН';
    }

    function formatStars(n) {
      return Math.max(0, Math.round(Number(n) || 0)).toLocaleString('en-US');
    }

    function pluralPayments(n) {
      const m10 = n % 10;
      const m100 = n % 100;
      if (m10 === 1 && m100 !== 11) return `${n} оплата`;
      if (m10 >= 2 && m10 <= 4 && (m100 < 12 || m100 > 14)) return `${n} оплати`;
      return `${n} оплат`;
    }

    function getInitials(name) {
      const parts = String(name || '?').trim().split(/\s+/);
      return ((parts[0]?.[0] || '') + (parts[1]?.[0] || '')).toUpperCase() || '?';
    }

    function normalizeCategory(cat) {
      const s = String(cat || '').toLowerCase();
      if (s.includes('donat') || s.includes('донат')) return 'donations';
      if (s.includes('prem') || s.includes('прем')) return 'premium';
      return 'notes';
    }

    function categoryLabel(cat) {
      const norm = normalizeCategory(cat);
      if (norm === 'donations') return 'Донат';
      if (norm === 'premium') return 'Преміум';
      return 'Нотки';
    }

    function isTxToday(tx) {
      if (typeof tx.is_today === 'boolean') return tx.is_today;
      if (typeof tx.timestamp === 'number') {
        const ts = tx.timestamp > 1e12 ? tx.timestamp : tx.timestamp * 1000;
        const d = new Date(ts);
        const now = new Date();
        return d.getFullYear() === now.getFullYear()
          && d.getMonth() === now.getMonth()
          && d.getDate() === now.getDate();
      }
      return true;
    }

    function formatTxTime(tx) {
      if (tx.time) return String(tx.time);
      if (typeof tx.timestamp === 'number') {
        const ts = tx.timestamp > 1e12 ? tx.timestamp : tx.timestamp * 1000;
        return new Date(ts).toLocaleTimeString('uk-UA', { hour: '2-digit', minute: '2-digit' });
      }
      return '—';
    }

    function formatAge(ageSec, lastSeen) {
      let s = ageSec;
      if (typeof s !== 'number' && typeof lastSeen === 'number') {
        const ts = lastSeen > 1e12 ? lastSeen / 1000 : lastSeen;
        s = Math.max(0, Math.round(Date.now() / 1000 - ts));
      }
      if (typeof s !== 'number' || Number.isNaN(s)) return '—';
      if (s < 60) return `${s} с тому`;
      if (s < 3600) return `${Math.floor(s / 60)} хв тому`;
      return `${Math.floor(s / 3600)} год тому`;
    }

    // =========================================================================
    // 3. INDEXEDDB ДЛЯ ОБКЛАДИНКИ
    // =========================================================================
    function idbOpen() {
      return new Promise((resolve, reject) => {
        if (!window.indexedDB) return reject(new Error('IndexedDB unavailable'));
        const req = indexedDB.open(IDB_NAME, 1);
        req.onupgradeneeded = () => {
          if (!req.result.objectStoreNames.contains(IDB_STORE)) {
            req.result.createObjectStore(IDB_STORE);
          }
        };
        req.onsuccess = () => resolve(req.result);
        req.onerror = () => reject(req.error);
      });
    }

    async function idbSet(value) {
      const db = await idbOpen();
      return new Promise((resolve, reject) => {
        const tx = db.transaction(IDB_STORE, 'readwrite');
        tx.objectStore(IDB_STORE).put(value, IDB_KEY);
        tx.oncomplete = () => { db.close(); resolve(); };
        tx.onerror = () => { db.close(); reject(tx.error); };
      });
    }

    async function idbGet() {
      const db = await idbOpen();
      return new Promise((resolve, reject) => {
        const tx = db.transaction(IDB_STORE, 'readonly');
        const req = tx.objectStore(IDB_STORE).get(IDB_KEY);
        req.onsuccess = () => { db.close(); resolve(req.result || null); };
        req.onerror = () => { db.close(); reject(req.error); };
      });
    }

    async function idbDelete() {
      const db = await idbOpen();
      return new Promise((resolve, reject) => {
        const tx = db.transaction(IDB_STORE, 'readwrite');
        tx.objectStore(IDB_STORE).delete(IDB_KEY);
        tx.oncomplete = () => { db.close(); resolve(); };
        tx.onerror = () => { db.close(); reject(tx.error); };
      });
    }

    function applyBannerStyles(wrapEl, imgEl, svgEl, dimEl, cfg) {
      if (!wrapEl || !imgEl || !svgEl || !dimEl) return;
      const height = Math.max(120, Math.min(320, Number(cfg.height) || 205));
      const fit = cfg.fit === 'cover' ? 'cover' : 'contain';
      const scale = Math.max(0.7, Math.min(2.0, (Number(cfg.scale) || 100) / 100));
      const posX = Math.max(0, Math.min(100, Number(cfg.posX ?? 50)));
      const posY = Math.max(0, Math.min(100, Number(cfg.posY ?? 50)));
      const dim = Math.max(0, Math.min(0.75, (Number(cfg.dim) || 0) / 100));

      wrapEl.style.height = `${height}px`;
      dimEl.style.opacity = String(dim);

      imgEl.style.objectFit = fit;
      imgEl.style.objectPosition = `${posX}% ${posY}%`;
      imgEl.style.transform = `scale(${scale})`;

      svgEl.setAttribute('preserveAspectRatio', fit === 'cover' ? 'xMidYMid slice' : 'xMidYMid meet');
      svgEl.style.transform = `scale(${scale})`;

      const targetSrc = (cfg.src || '').trim() || './cover.jpg';
      if (imgEl.dataset.appliedSrc !== targetSrc) {
        imgEl.dataset.appliedSrc = targetSrc;
        imgEl.onload = () => {
          imgEl.style.display = 'block';
          svgEl.style.display = 'none';
        };
        imgEl.onerror = () => {
          imgEl.style.display = 'none';
          svgEl.style.display = 'block';
        };
        imgEl.src = targetSrc;
      }
    }

    function applyMainBanner() {
      applyBannerStyles(
        document.getElementById('mainBannerWrap'),
        document.getElementById('mainBannerImg'),
        document.getElementById('mainBannerFallback'),
        document.getElementById('mainBannerDim'),
        bannerConfig
      );
    }

    async function loadBannerConfig() {
      const metaRaw = safeLSGet(LS_BANNER_META_KEY);
      if (metaRaw) {
        try { bannerConfig = { ...DEFAULT_BANNER, ...JSON.parse(metaRaw) }; } catch (_) {}
      }
      applyMainBanner();
      try {
        const stored = await idbGet();
        if (stored && typeof stored === 'object') {
          bannerConfig = { ...DEFAULT_BANNER, ...stored };
          applyMainBanner();
        }
      } catch (_) {}
    }

    // =========================================================================
    // 4. ОПИТУВАННЯ /api/status ТА КЕРУВАННЯ БОТАМИ
    // =========================================================================
    function applyStatusPayload(data) {
      const container = (data && typeof data.bots === 'object' && data.bots !== null) ? data.bots : data;
      const isDetailed = BOTS.some(b => container && typeof container[b.key] === 'object' && container[b.key] !== null);
      lastFormat = isDetailed ? 'detailed JSON' : 'boolean JSON';

      BOTS.forEach(bot => {
        const entry = container ? container[bot.key] : undefined;
        if (typeof entry === 'boolean') {
          botStates[bot.key] = { status: entry ? 'online' : 'offline', enabled: true, lastSeen: null, ageSec: null, latencyMs: null };
        } else if (entry && typeof entry === 'object') {
          const isOnline = Boolean(entry.online ?? entry.active ?? entry.is_online ?? true);
          const isEnabled = entry.enabled === undefined ? true : Boolean(entry.enabled);
          botStates[bot.key] = {
            status: isOnline ? 'online' : 'offline',
            enabled: isEnabled,
            lastSeen: typeof entry.last_seen === 'number' ? entry.last_seen : null,
            ageSec: typeof entry.age_sec === 'number' ? entry.age_sec : null,
            latencyMs: typeof entry.latency_ms === 'number' ? entry.latency_ms : null
          };
        }
      });

      if (data && typeof data.wallet === 'object' && data.wallet !== null) {
        const rawTxs = Array.isArray(data.wallet.transactions) ? data.wallet.transactions : [];
        const txs = rawTxs.map(t => ({ ...t, avatar_url: resolveApiAssetUrl(t.avatar_url) }));
        const computedTotal = txs.reduce((acc, t) => acc + (Number(t.amount) || 0), 0);
        const computedToday = txs.filter(isTxToday).reduce((acc, t) => acc + (Number(t.amount) || 0), 0);
        walletState = {
          balance: typeof data.wallet.balance === 'number' ? data.wallet.balance : computedTotal,
          todayTotal: typeof data.wallet.today_total === 'number' ? data.wallet.today_total : computedToday,
          transactions: txs
        };
      }
    }

    async function refreshStatuses(manual = false) {
      const url = getApiUrl();
      const btn = document.getElementById('refreshBtn');
      const warn = document.getElementById('httpWarnBox');
      if (warn) warn.style.display = url.startsWith('http://') ? 'block' : 'none';

      if (!url) {
        sourceMode = 'local_active';
        lastError = '';
        renderAll();
        if (manual) showToast('Локальний режим: усі боти активні');
        return;
      }

      btn?.classList.add('spinning');
      const controller = new AbortController();
      const timer = setTimeout(() => controller.abort(), FETCH_TIMEOUT_MS);

      try {
        const res = await fetch(url, {
          method: 'GET',
          cache: 'no-store',
          signal: controller.signal,
          headers: {
            'Accept': 'application/json',
            'X-Telegram-Init-Data': tg?.initData || ''
          }
        });
        clearTimeout(timer);

        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const json = await res.json();
        applyStatusPayload(json);
        sourceMode = 'api';
        lastError = '';
        lastCheckTime = new Date().toLocaleTimeString('uk-UA');
        if (manual) showToast('Дані оновлено');
      } catch (err) {
        clearTimeout(timer);
        sourceMode = 'api_error';
        lastError = err.name === 'AbortError'
          ? 'Таймаут (6 с) — сервер не відповідає'
          : (err.message || 'Помилка зʼєднання або CORS');
        lastCheckTime = new Date().toLocaleTimeString('uk-UA');
        if (manual) showToast('Немає звʼязку з API');
      } finally {
        btn?.classList.remove('spinning');
        renderAll();
      }
    }

    async function toggleBotEnabled(botKey, checkboxEl) {
      const toggleUrl = resolveApiEndpoint('/api/bot/toggle');
      const nextEnabled = Boolean(checkboxEl.checked);

      if (!toggleUrl || sourceMode !== 'api') {
        botStates[botKey].enabled = nextEnabled;
        renderAll();
        updateOpenBotSheet();
        showToast(nextEnabled ? 'Бота увімкнено' : 'Бота поставлено на паузу');
        return;
      }

      haptic('medium');
      checkboxEl.disabled = true;

      try {
        const res = await fetch(toggleUrl, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'X-Telegram-Init-Data': tg?.initData || ''
          },
          body: JSON.stringify({ bot_key: botKey, enabled: nextEnabled })
        });

        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        const confirmed = Boolean(data.enabled);
        botStates[botKey].enabled = confirmed;
        checkboxEl.checked = confirmed;
        renderAll();
        updateOpenBotSheet();
        showToast(confirmed ? 'Бота увімкнено' : 'Бота поставлено на паузу');
      } catch (err) {
        checkboxEl.checked = !nextEnabled;
        showToast('Не вдалося змінити стан бота');
      } finally {
        checkboxEl.disabled = false;
      }
    }

    function saveApiUrl() {
      const val = document.getElementById('apiUrlInput').value.trim();
      if (!val) { clearApiUrl(); return; }
      safeLSSet(LS_API_KEY, val);
      refreshStatuses(true);
    }

    function clearApiUrl() {
      safeLSRemove(LS_API_KEY);
      document.getElementById('apiUrlInput').value = '';
      sourceMode = 'local_active';
      lastError = '';
      lastFormat = '—';
      BOTS.forEach(b => { botStates[b.key].status = 'online'; });
      walletState = { balance: 0, todayTotal: 0, transactions: [] };
      renderAll();
      showToast('URL очищено');
    }

    // =========================================================================
    // 5. РЕНДЕР ІНТЕРФЕЙСУ
    // =========================================================================
    function renderOwnerCard() {
      const fullName = tgUser
        ? [tgUser.first_name, tgUser.last_name].filter(Boolean).join(' ')
        : 'Власник';
      const username = tgUser?.username ? `@${tgUser.username}` : '@lyra_creator';

      document.getElementById('ownerName').textContent = fullName;
      document.getElementById('ownerMeta').textContent = `${username} • ID: ${OWNER_GAME_ID}`;
      document.getElementById('ownerInitials').textContent = getInitials(fullName);

      const img = document.getElementById('ownerAvatarImg');
      if (tgUser?.photo_url) {
        img.src = tgUser.photo_url;
        img.style.display = 'block';
      } else {
        img.style.display = 'none';
      }
    }

    function renderHome() {
      document.getElementById('homeTodayStars').textContent = `+${formatStars(walletState.todayTotal)}`;

      const hFilters = [
        { id: 'chats', label: 'Чати (0)' },
        { id: 'users', label: 'Користувачі (0)' },
        { id: 'top_chats', label: 'Топ чати' },
        { id: 'top_users', label: 'Топ користувачі' }
      ];
      document.getElementById('homeFilterRow').innerHTML = hFilters.map(f =>
        `<button class="chip ${homeFilter === f.id ? 'gold-active' : ''}" onclick="setHomeFilter('${f.id}')">${f.label}</button>`
      ).join('');

      const titles = {
        chats: 'Усі чати',
        users: 'Користувачі',
        top_chats: 'Топ чати',
        top_users: 'Топ користувачі'
      };
      const emptyTexts = {
        chats: ['Поки немає чатів', 'Додай ботів Lyra в групи — і вони зʼявляться в цьому списку.'],
        users: ['Поки немає користувачів', 'Тут відображатиметься статистика активних учасників.'],
        top_chats: ['Поки немає топ чатів', 'Коли чати почнуть проявляти активність, рейтинг сформується автоматично.'],
        top_users: ['Поки немає внесків', 'Тут зʼявляться найактивніші користувачі екосистеми.']
      };

      document.getElementById('homeListTitle').textContent = titles[homeFilter] || 'Топ чати';
      const [eTitle, eSub] = emptyTexts[homeFilter] || emptyTexts.top_chats;

      document.getElementById('homeListContainer').innerHTML = `
        <div class="empty-state">
          <div class="empty-state-icon">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
            </svg>
          </div>
          <div class="empty-state-title">${escapeHtml(eTitle)}</div>
          <div class="empty-state-sub">${escapeHtml(eSub)}</div>
        </div>
      `;
    }

    function renderAnalytics() {
      const periods = [
        { id: 'today', label: 'Сьогодні' },
        { id: '7d', label: '7 днів' },
        { id: '30d', label: '30 днів' },
        { id: '90d', label: '90 днів' },
        { id: 'all', label: 'За весь час' }
      ];
      document.getElementById('analyticsPeriodRow').innerHTML = periods.map(p =>
        `<button class="chip ${analyticsPeriod === p.id ? 'active' : ''}" onclick="setAnalyticsPeriod('${p.id}')">${p.label}</button>`
      ).join('');

      const activeLabel = periods.find(p => p.id === analyticsPeriod)?.label || '7 днів';
      document.getElementById('anChartsTitle').textContent = `Графіки по ботах (${activeLabel})`;
      document.getElementById('anStarsVal').textContent = `${formatStars(walletState.todayTotal)}`;
      document.getElementById('anStarsTotal').textContent = `${formatStars(walletState.balance)} всього`;

      document.getElementById('analyticsBotsCharts').innerHTML = BOTS.map(bot => `
        <div class="chart-bot-card">
          <div class="chart-bot-left">
            <div class="bot-avatar" style="--bot-color:${bot.color}">
              ${renderBotAvatarInner(bot)}
            </div>
            <div class="bot-info">
              <div class="bot-name">${escapeHtml(bot.name)}</div>
              <div class="chart-bot-meta">0 запитів • 0%</div>
            </div>
          </div>
          <div class="sparkline-box">
            <svg width="108" height="28" viewBox="0 0 108 28" fill="none">
              <line x1="2" y1="22" x2="106" y2="22" stroke="${bot.color}" stroke-opacity="0.45" stroke-width="2" stroke-linecap="round"/>
            </svg>
            <span class="sparkline-days">Пн Вт Ср Чт Пт Сб Нд</span>
          </div>
        </div>
      `).join('');
    }

    function countActive(list = BOTS) {
      return list.filter(b => getEffectiveStatus(botStates[b.key]) === 'online').length;
    }

    function countPaused(list = BOTS) {
      return list.filter(b => getEffectiveStatus(botStates[b.key]) === 'paused').length;
    }

    function countOffline(list = BOTS) {
      return list.filter(b => botStates[b.key].status === 'offline').length;
    }

    function renderWallet() {
      document.getElementById('walletBalance').textContent = formatStars(walletState.balance);
      document.getElementById('walletToday').textContent = `+${formatStars(walletState.todayTotal)}`;

      const wFilters = [
        { id: 'all', label: 'Усі' },
        { id: 'premium', label: 'Преміум' },
        { id: 'notes', label: 'Нотки' },
        { id: 'today', label: 'Сьогодні' },
        { id: 'donations', label: 'Донати' }
      ];
      document.getElementById('walletFilterRow').innerHTML = wFilters.map(f =>
        `<button class="chip ${walletFilter === f.id ? 'gold-active' : ''}" onclick="setWalletFilter('${f.id}')">${f.label}</button>`
      ).join('');

      const filteredTx = (walletState.transactions || []).filter(tx => {
        if (walletFilter === 'premium') return normalizeCategory(tx.category) === 'premium';
        if (walletFilter === 'notes') return normalizeCategory(tx.category) === 'notes';
        if (walletFilter === 'donations') return normalizeCategory(tx.category) === 'donations';
        if (walletFilter === 'today') return isTxToday(tx);
        return true;
      });

      const container = document.getElementById('walletGroups');
      if (!filteredTx.length) {
        const hasAny = (walletState.transactions || []).length > 0;
        container.innerHTML = `
          <div class="empty-state" style="border-color: rgba(245,185,66,0.24);">
            <div class="empty-state-title">${hasAny ? 'Немає оплат за цим фільтром' : 'Історія надходжень поки порожня'}</div>
            <div class="empty-state-sub">
              ${hasAny
                ? 'Спробуй обрати іншу категорію вище.'
                : 'Коли користувачі оплачуватимуть Преміум, Нотки або надсилатимуть Донати в ботах, надходження Stars зʼявляться тут.'}
            </div>
          </div>
        `;
        return;
      }

      const groupsMap = new Map();
      filteredTx.forEach(tx => {
        const key = tx.bot_key || 'chat_manager';
        if (!groupsMap.has(key)) groupsMap.set(key, []);
        groupsMap.get(key).push(tx);
      });

      const orderedKeys = [
        ...BOTS.map(b => b.key).filter(k => groupsMap.has(k)),
        ...[...groupsMap.keys()].filter(k => !BOTS.some(b => b.key === k))
      ];

      container.innerHTML = orderedKeys.map(key => {
        const bot = BOTS.find(b => b.key === key) || { key, name: key, color: '#38bdf8', mono: 'LY' };
        const items = groupsMap.get(key);
        const groupSum = items.reduce((s, t) => s + (Number(t.amount) || 0), 0);

        const rowsHtml = items.map(tx => {
          const userImg = tx.avatar_url
            ? `<img class="avatar-img" src="${escapeHtml(tx.avatar_url)}" alt="" loading="lazy" onerror="this.style.display='none'" />`
            : '';

          return `
            <div class="tx-row">
              <div class="tx-left">
                <div class="tx-avatar">
                  <span>${escapeHtml(getInitials(tx.user_name))}</span>
                  ${userImg}
                </div>
                <div class="bot-info">
                  <div class="tx-user-name">${escapeHtml(tx.user_name || 'Користувач')}</div>
                  <div class="tx-user-id">ID: ${escapeHtml(tx.user_id ?? '—')}</div>
                </div>
              </div>
              <div class="tx-right">
                <span class="tx-amount">+${formatStars(tx.amount)}</span>
                <span class="tx-cat">• ${escapeHtml(categoryLabel(tx.category))}</span>
                <span class="tx-time">${escapeHtml(formatTxTime(tx))}</span>
              </div>
            </div>
          `;
        }).join('');

        return `
          <div class="wallet-group-card">
            <div class="wallet-group-head">
              <div class="wallet-group-bot">
                <div class="wallet-bot-badge" style="--bot-color:${bot.color}">
                  ${renderBotAvatarInner(bot)}
                </div>
                <div class="wallet-group-name">${escapeHtml(bot.name)}</div>
              </div>
              <div class="wallet-group-meta">
                <span>${pluralPayments(items.length)} •</span>
                <span class="wallet-group-sum">+${formatStars(groupSum)}</span>
              </div>
            </div>
            ${rowsHtml}
          </div>
        `;
      }).join('');
    }

    function renderAll() {
      const activeCount = countActive();
      const pausedCount = countPaused();
      const offlineCount = countOffline();
      const total = BOTS.length;

      const topStatus = document.getElementById('topStatus');
      const topDot = document.getElementById('topStatusDot');
      const topText = document.getElementById('topStatusText');
      topStatus.className = 'top-status';
      topDot.className = 'status-dot';

      const cls = activeCount === total ? 'online' : (activeCount === 0 && pausedCount === 0) ? 'offline' : 'partial';
      topStatus.classList.add(cls);
      topDot.classList.add(cls);
      topText.textContent = activeCount === total ? 'online' : `online (${activeCount}/${total})`;

      document.getElementById('botsTabSummary').textContent = pausedCount > 0
        ? `${activeCount} / ${total} • пауза: ${pausedCount}`
        : `${activeCount} / ${total} онлайн`;

      const filters = [
        { id: 'all', label: `Усі (${total})` },
        { id: 'manager', label: 'Chat-manager (6)' },
        { id: 'overdrive', label: 'Overdrive (1)' },
        { id: 'online', label: `Онлайн (${activeCount})` },
        { id: 'paused', label: `Пауза (${pausedCount})` },
        { id: 'offline', label: `Офлайн (${offlineCount})` }
      ];
      document.getElementById('botsFilterRow').innerHTML = filters.map(f =>
        `<button class="chip ${botsFilter === f.id ? 'active' : ''}" onclick="setBotsFilter('${f.id}')">${f.label}</button>`
      ).join('');

      const filtered = BOTS.filter(b => {
        const eff = getEffectiveStatus(botStates[b.key]);
        if (botsFilter === 'manager') return b.group === 'manager';
        if (botsFilter === 'overdrive') return b.group === 'overdrive';
        if (botsFilter === 'online') return eff === 'online';
        if (botsFilter === 'paused') return eff === 'paused';
        if (botsFilter === 'offline') return eff === 'offline';
        return true;
      });

      document.getElementById('botsFullList').innerHTML = filtered.length
        ? filtered.map(bot => {
            const info = botStates[bot.key];
            const eff = getEffectiveStatus(info);
            const ageText = formatAge(info.ageSec, info.lastSeen);
            const rowClass = eff === 'offline' ? 'is-offline' : eff === 'paused' ? 'is-paused' : '';
            const subtitle = eff === 'paused'
              ? `${bot.key} • поставлено на паузу`
              : `${bot.key}${ageText !== '—' ? ` • ${ageText}` : ''}`;

            return `
              <div class="bot-row ${rowClass}" onclick="openBotDetail('${bot.key}')">
                <div class="bot-row-left">
                  <div class="bot-avatar" style="--bot-color:${bot.color}">
                    ${renderBotAvatarInner(bot)}
                  </div>
                  <div class="bot-info">
                    <div class="bot-name">${escapeHtml(bot.name)}</div>
                    <div class="bot-key">${escapeHtml(subtitle)}</div>
                  </div>
                </div>
                <span class="status-pill ${eff}">${statusLabel(eff)}</span>
              </div>
            `;
          }).join('')
        : `<div class="empty-slot">Немає ботів за цим фільтром</div>`;

      renderHome();
      renderAnalytics();
      renderWallet();

      const currentUrl = getApiUrl();
      document.getElementById('diagBox').innerHTML =
        `URL: ${escapeHtml(currentUrl || 'не задано (локальний режим)')}<br>` +
        `Режим: ${escapeHtml(sourceMode)}<br>` +
        `Формат: ${escapeHtml(lastFormat)}<br>` +
        `Оплат у базі: ${(walletState.transactions || []).length}<br>` +
        `Остання перевірка: ${escapeHtml(lastCheckTime || '—')}<br>` +
        `Помилка: ${escapeHtml(lastError || 'немає')}`;

      if (openDetailBotKey) updateOpenBotSheet();
    }

    function setHomeFilter(f) { haptic('light'); homeFilter = f; renderHome(); }
    function setAnalyticsPeriod(p) { haptic('light'); analyticsPeriod = p; renderAnalytics(); }
    function setBotsFilter(f) { haptic('light'); botsFilter = f; renderAll(); }
    function setWalletFilter(f) { haptic('light'); walletFilter = f; renderWallet(); }

    function switchTab(tabId) {
      haptic('light');
      document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
      document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
      document.getElementById(`tab-${tabId}`)?.classList.add('active');
      const navTarget = tabId === 'analytics' ? 'home' : tabId;
      document.querySelector(`.nav-btn[data-tab="${navTarget}"]`)?.classList.add('active');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    // =========================================================================
    // 6. BOTTOM SHEETS
    // =========================================================================
    function openSheet(html) {
      document.getElementById('sheetContent').innerHTML = `<div class="sheet-handle"></div>${html}`;
      document.getElementById('sheetBackdrop').classList.add('open');
      try { tg?.BackButton?.show(); } catch (_) {}
    }

    function closeSheet() {
      document.getElementById('sheetBackdrop').classList.remove('open');
      draftBanner = null;
      openDetailBotKey = null;
      try { tg?.BackButton?.hide(); } catch (_) {}
    }

    function openWithdrawSheet() {
      haptic('light');
      openDetailBotKey = null;
      openSheet(`
        <div class="sheet-header">
          <div class="sheet-title">Виведення Telegram Stars</div>
          <span class="profile-meta">${formatStars(walletState.balance)} Stars</span>
        </div>
        <p class="panel-text">
          Виведення Telegram Stars здійснюється у TON через платформу <b>Fragment</b> після 21-денного холду від моменту оплати.
        </p>
        <div class="diag-box">
          Загальний баланс: ${formatStars(walletState.balance)} Stars<br>
          За сьогодні: +${formatStars(walletState.todayTotal)} Stars<br>
          Всього оплат: ${(walletState.transactions || []).length}
        </div>
        <button class="btn btn-gold" onclick="openFragment()">Відкрити Fragment</button>
        <button class="btn" onclick="closeSheet()">Закрити</button>
      `);
    }

    function openFragment() {
      const url = 'https://fragment.com/stars';
      if (tg?.openLink) tg.openLink(url);
      else window.open(url, '_blank');
    }

    function openBotDetail(key) {
      haptic('light');
      const bot = BOTS.find(b => b.key === key);
      if (!bot) return;
      openDetailBotKey = key;
      const info = botStates[key];
      const eff = getEffectiveStatus(info);
      const isEnabled = info.enabled !== false;
      const age = formatAge(info.ageSec, info.lastSeen);

      openSheet(`
        <div class="sheet-header">
          <div style="display:flex; align-items:center; gap:10px;">
            <div class="bot-avatar" style="--bot-color:${bot.color}; width:44px; height:44px;">
              ${renderBotAvatarInner(bot)}
            </div>
            <div>
              <div class="sheet-title">${escapeHtml(bot.name)}</div>
              <div class="bot-key">API key: ${bot.key}</div>
            </div>
          </div>
          <span class="status-pill ${eff}" id="sheetBotPill">${statusLabel(eff)}</span>
        </div>

        <div class="control-card">
          <div>
            <div class="control-title">Робота бота</div>
            <div class="control-sub ${isEnabled ? 'is-on' : 'is-off'}" id="sheetBotControlSub">
              ${isEnabled ? 'Увімкнено • бот відповідає в чатах' : 'Вимкнено • бот поставлено на паузу'}
            </div>
          </div>
          <label class="switch" aria-label="Увімкнути або вимкнути бота">
            <input
              type="checkbox"
              id="sheetBotToggle"
              ${isEnabled ? 'checked' : ''}
              onchange="toggleBotEnabled('${bot.key}', this)"
            />
            <span class="switch-slider"></span>
          </label>
        </div>

        <div class="diag-box" id="sheetBotDiag">
          Профіль: ${bot.group === 'overdrive' ? 'LYRA | Overdrive (окремий)' : 'LYRA | Chat-manager (група з 6)'}<br>
          Остання активність: ${escapeHtml(age)}
        </div>
        <button class="btn" onclick="closeSheet()">Закрити</button>
      `);
    }

    function updateOpenBotSheet() {
      if (!openDetailBotKey) return;
      const bot = BOTS.find(b => b.key === openDetailBotKey);
      const info = botStates[openDetailBotKey];
      if (!bot || !info) return;

      const eff = getEffectiveStatus(info);
      const isEnabled = info.enabled !== false;
      const age = formatAge(info.ageSec, info.lastSeen);

      const pill = document.getElementById('sheetBotPill');
      if (pill) {
        pill.className = `status-pill ${eff}`;
        pill.textContent = statusLabel(eff);
      }

      const sub = document.getElementById('sheetBotControlSub');
      if (sub) {
        sub.className = `control-sub ${isEnabled ? 'is-on' : 'is-off'}`;
        sub.textContent = isEnabled
          ? 'Увімкнено • бот відповідає в чатах'
          : 'Вимкнено • бот поставлено на паузу';
      }

      const toggle = document.getElementById('sheetBotToggle');
      if (toggle && !toggle.disabled) toggle.checked = isEnabled;

      const diag = document.getElementById('sheetBotDiag');
      if (diag) {
        diag.innerHTML =
          `Профіль: ${bot.group === 'overdrive' ? 'LYRA | Overdrive (окремий)' : 'LYRA | Chat-manager (група з 6)'}<br>` +
          `Остання активність: ${escapeHtml(age)}`;
      }
    }

    function openBannerEditor() {
      if (!canEditBanner) return;
      haptic('light');
      openDetailBotKey = null;
      draftBanner = { ...bannerConfig };
      const fallbackSvgMarkup = document.getElementById('mainBannerFallback').innerHTML;

      openSheet(`
        <div class="sheet-header">
          <div class="sheet-title">Редактор обкладинки</div>
          <button class="btn" style="padding:5px 10px; font-size:11px;" onclick="applyAuto169()">16:9 Авто</button>
        </div>

        <div class="editor-preview" id="prevWrap">
          <img id="prevImg" class="banner-media" alt="Прев'ю" />
          <svg id="prevSvg" class="banner-media" viewBox="0 0 1280 720" preserveAspectRatio="xMidYMid meet" style="display:none;" xmlns="http://www.w3.org/2000/svg">${fallbackSvgMarkup}</svg>
          <div class="banner-dim" id="prevDim"></div>
          <div class="banner-fade"></div>
        </div>

        <div>
          <label class="field-label" for="bannerFileInput">Завантажити фото з пристрою</label>
          <input id="bannerFileInput" class="text-input" type="file" accept="image/*" />
        </div>

        <div>
          <label class="field-label" for="bannerUrlInput">Або URL зображення (порожнє = ./cover.jpg)</label>
          <input id="bannerUrlInput" class="text-input" type="url" value="${escapeHtml(draftBanner.src.startsWith('data:') ? '' : draftBanner.src)}" placeholder="./cover.jpg або https://..." />
        </div>

        <div class="btn-row">
          <button class="btn ${draftBanner.fit === 'contain' ? 'btn-accent' : ''}" id="fitContainBtn" onclick="setDraftFit('contain')">Вмістити (100%)</button>
          <button class="btn ${draftBanner.fit === 'cover' ? 'btn-accent' : ''}" id="fitCoverBtn" onclick="setDraftFit('cover')">Заповнити</button>
        </div>

        <div class="slider-row">
          <div class="slider-head"><span>Висота</span><span id="valHeight">${draftBanner.height}px</span></div>
          <input type="range" id="rngHeight" min="140" max="280" value="${draftBanner.height}" />
        </div>
        <div class="slider-row">
          <div class="slider-head"><span>Масштаб</span><span id="valScale">${draftBanner.scale}%</span></div>
          <input type="range" id="rngScale" min="70" max="200" value="${draftBanner.scale}" />
        </div>
        <div class="slider-row">
          <div class="slider-head"><span>Позиція X</span><span id="valPosX">${draftBanner.posX}%</span></div>
          <input type="range" id="rngPosX" min="0" max="100" value="${draftBanner.posX}" />
        </div>
        <div class="slider-row">
          <div class="slider-head"><span>Позиція Y</span><span id="valPosY">${draftBanner.posY}%</span></div>
          <input type="range" id="rngPosY" min="0" max="100" value="${draftBanner.posY}" />
        </div>
        <div class="slider-row">
          <div class="slider-head"><span>Затемнення</span><span id="valDim">${draftBanner.dim}%</span></div>
          <input type="range" id="rngDim" min="0" max="70" value="${draftBanner.dim}" />
        </div>

        <div class="btn-row">
          <button class="btn btn-accent" onclick="saveBannerChanges()">Зберегти зміни</button>
          <button class="btn btn-danger" onclick="resetBanner()">Скинути</button>
        </div>
      `);

      const updatePrev = () => applyBannerStyles(
        document.getElementById('prevWrap'),
        document.getElementById('prevImg'),
        document.getElementById('prevSvg'),
        document.getElementById('prevDim'),
        draftBanner
      );
      updatePrev();

      document.getElementById('bannerFileInput').addEventListener('change', (e) => {
        const file = e.target.files?.[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = () => {
          const img = new Image();
          img.onload = () => {
            const maxW = 1280;
            const ratio = img.width > maxW ? maxW / img.width : 1;
            const canvas = document.createElement('canvas');
            canvas.width = Math.round(img.width * ratio);
            canvas.height = Math.round(img.height * ratio);
            canvas.getContext('2d').drawImage(img, 0, 0, canvas.width, canvas.height);
            draftBanner.src = canvas.toDataURL('image/jpeg', 0.86);
            updatePrev();
          };
          img.src = reader.result;
        };
        reader.readAsDataURL(file);
      });

      document.getElementById('bannerUrlInput').addEventListener('input', (e) => {
        draftBanner.src = e.target.value.trim();
        updatePrev();
      });

      const bindSlider = (id, key, labelId, unit) => {
        document.getElementById(id).addEventListener('input', (e) => {
          draftBanner[key] = Number(e.target.value);
          document.getElementById(labelId).textContent = `${draftBanner[key]}${unit}`;
          updatePrev();
        });
      };
      bindSlider('rngHeight', 'height', 'valHeight', 'px');
      bindSlider('rngScale', 'scale', 'valScale', '%');
      bindSlider('rngPosX', 'posX', 'valPosX', '%');
      bindSlider('rngPosY', 'posY', 'valPosY', '%');
      bindSlider('rngDim', 'dim', 'valDim', '%');
    }

    function setDraftFit(fit) {
      if (!draftBanner) return;
      draftBanner.fit = fit;
      document.getElementById('fitContainBtn')?.classList.toggle('btn-accent', fit === 'contain');
      document.getElementById('fitCoverBtn')?.classList.toggle('btn-accent', fit === 'cover');
      applyBannerStyles(
        document.getElementById('prevWrap'),
        document.getElementById('prevImg'),
        document.getElementById('prevSvg'),
        document.getElementById('prevDim'),
        draftBanner
      );
    }

    function applyAuto169() {
      if (!draftBanner) return;
      const w = document.getElementById('mainBannerWrap')?.clientWidth || 390;
      const autoH = Math.max(140, Math.min(280, Math.round(w * 9 / 16)));
      draftBanner.height = autoH;
      draftBanner.fit = 'contain';
      draftBanner.scale = 100;
      draftBanner.posX = 50;
      draftBanner.posY = 50;
      document.getElementById('rngHeight').value = autoH;
      document.getElementById('valHeight').textContent = `${autoH}px`;
      document.getElementById('rngScale').value = 100;
      document.getElementById('valScale').textContent = '100%';
      document.getElementById('rngPosX').value = 50;
      document.getElementById('valPosX').textContent = '50%';
      document.getElementById('rngPosY').value = 50;
      document.getElementById('valPosY').textContent = '50%';
      setDraftFit('contain');
    }

    async function saveBannerChanges() {
      if (!draftBanner) return;
      bannerConfig = { ...draftBanner };
      applyMainBanner();
      const meta = { ...bannerConfig };
      if (meta.src.startsWith('data:')) meta.src = '';
      safeLSSet(LS_BANNER_META_KEY, JSON.stringify(meta));
      try { await idbSet(bannerConfig); } catch (_) {}
      closeSheet();
      showToast('Обкладинку збережено');
    }

    async function resetBanner() {
      bannerConfig = { ...DEFAULT_BANNER };
      applyMainBanner();
      safeLSRemove(LS_BANNER_META_KEY);
      try { await idbDelete(); } catch (_) {}
      closeSheet();
      showToast('Скинуто до стандартного фону');
    }

    // =========================================================================
    // 7. СТАРТ
    // =========================================================================
    (async function init() {
      if (canEditBanner) {
        document.getElementById('editBannerBtn').style.display = 'inline-flex';
        document.getElementById('settingsBannerCard').style.display = 'flex';
      }
      document.getElementById('apiUrlInput').value = getApiUrl();
      await loadBannerConfig();
      await loadAvatarsVersion();
      renderOwnerCard();
      renderAll();
      await refreshStatuses(false);
      setInterval(() => {
        if (!document.hidden && getApiUrl()) {
          refreshStatuses(false);
        }
      }, POLL_INTERVAL_MS);
    })();
  </script>
</body>
</html>

А тут?
