# Root-路 CTF 2026

- **日期**: 2026/06/05
- **地點**: NTUST (國立台灣科技大學)
- **主辦**: OffSec (OSCP+ Launch in Taiwan)
- **結果**: 4/4 All Completed (滿分 85 分)

## 賽事簡介

Root-路 是一場為慶祝 OSCP+ 在台灣上線而舉辦的 4 階段 CTF 競賽，涵蓋 AI 漏洞利用、供應鏈攻擊、多階段滲透鏈及記憶體攻擊與權限提升。

## 題目總覽

| # | 題目名稱 | 資料夾 | 分數 | 狀態 |
|---|---------|--------|------|------|
| 1 | Chatty — The Silicon Mind | `Mission1_Chatty_AI-NoSQL/` | 20 | Completed |
| 2 | SupplyChain — Poisoned Pipeline | `Mission2_SupplyChain_Poisoned-Pipeline/` | 20 | Completed |
| 3 | Production — The Chained Path | `Mission3_Production_Chained-Path/` | 20 | Completed |
| 4 | Osaka — The Core Protocol | `Mission4_Osaka_Memory-Privileges/` | 25 | Completed |

## Mission 1: The Silicon Mind (AI & NoSQL) — 20 pts

針對暴露的 LLM 介面，識別並利用 CVE-2021-22911 (Rocket.Chat NoSQL Injection)。透過進階列舉發現 NoSQL 注入點，證明即使是 AI 介面也無法免於經典注入攻擊。

**關鍵技術**: LLM enumeration, NoSQL injection, CVE-2021-22911

## Mission 2: Poisoned Pipeline (Supply Chain Attack) — 20 pts

滲透企業內部 Python 套件倉庫。利用缺乏認證機制及 Dependency Confusion 劫持自動更新流程取得初始程式碼執行權限，最後透過 sudo pip 的錯誤設定提權至 root。

**關鍵技術**: DevPI, Dependency Confusion, pip privilege escalation via sudo

## Mission 3: The Chained Path (SSRF to Root) — 20 pts

執行多階段攻擊鏈：從 SSRF 洩漏憑證開始，透過 File Inclusion 進入內部網路服務，破解 bcrypt 雜湊，利用 Git post-merge hook 橫向移動，最終透過 sudo Git 的 command injection 提權至 root。

**關鍵技術**: SSRF, LFI, bcrypt cracking, Git hooks, sudo git abuse

## Mission 4: The Core Protocol (Memory & Privileges) — 25 pts

回歸漏洞利用基礎。透過 FTP 列舉與 Buffer Overflow 攻擊取得初始存取權限，再利用 Windows 特有的 SeDebug 與 SeLoadDriver token 提權至完整管理員控制。

**關鍵技術**: FTP enumeration, Buffer Overflow, SeDebug token, SeLoadDriver privilege escalation
