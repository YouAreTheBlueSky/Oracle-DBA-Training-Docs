# Oracle DBA 初階訓練教材（v2）

Oracle Database 19c 初階 DBA 訓練教材，共 **10 章 251 頁**，全部為 16.67×9.38 吋（16:9）可編輯 PPTX。
另附三份參考教材：19c 安裝教學、Installation Guide（Word）、Tablespace 管理指南。

## 教材清單

| 章 | 主題 | 英文標題 | 頁數 | 檔案 |
|---|---|---|---:|---|
| 00 | 課程總覽 | Course Overview | 9 | `00_Oracle_DBA_初階課程總覽.pptx` |
| 01 | 儲存、記憶體與程序架構 | Storage, Memory & Process | 31 | `01_Oracle_DBA_儲存記憶體與程序架構_v2.pptx` |
| 02 | 資料庫建置與日常管理 | Oracle DBA Fundamentals | 46 | `02_Oracle_DBA_建置與日常管理_v2.pptx` |
| 03 | Oracle Net Services 與連線設定 | Oracle Net Services and Connectivity | 15 | `03_Oracle_DBA_Net_Services_v2.pptx` |
| 04 | 備份與復原 | Oracle Database Backup and Recovery | 28 | `04_Oracle_DBA_備份與復原_v2.pptx` |
| 05 | 安全性管理 | Oracle Database Security Management | 16 | `05_Oracle_DBA_安全性管理_v2.pptx` |
| 06 | 效能診斷與調校（五份合併＋Part 6） | Oracle Database Performance Tuning | 48 | `06_Oracle_DBA_效能診斷與調校_v2.pptx` |
| 07 | 資料庫公用程式 | Oracle Database Utilities | 19 | `07_Oracle_DBA_公用程式_v2.pptx` |
| 08 | 作業系統前置與 EM 管理工具 | Miscellaneous Oracle Database Topics | 10 | `08_Oracle_DBA_作業系統與EM工具_v2.pptx` |
| 09 | PL/SQL 範例 | PL/SQL Samples for Oracle DBAs | 22 | `09_Oracle_DBA_PLSQL_v2.pptx` |
| 10 | 附錄：小工具與作業系統排程 | Appendixes — Utilities and Scheduling | 16 | `10_Oracle_DBA_附錄_v2.pptx` |

## 其他教材

| 檔案 | 內容 |
|---|---|
| `Oracle Database Tablespace 管理指南.pptx` | 15 頁，13.33×7.5 吋；觀念演進、空間監控與擴容、TEMP/UNDO 排錯、生產配置標準 |
| `Oracle Database 19c Standard 2 Installation Guide-20261129.docx` | 安裝文件：preinstall、software only、patch、DBCA 建 CDB+PDB、listener 設定、開關機、命名規則、Flashback 救援 |
| `db-19c-architecture-白皮書.pdf` | Oracle 官方 *Oracle Database 19c Technical Architecture*（33 頁） |
| `deliver_install/Oracle_19c_SE_安裝教學.pptx` | 28 頁安裝教學簡報（Software Only 8 個精靈畫面、DBCA 7 個精靈畫面、TNS 設定） |

## 教材規格

- 畫布：16.67 × 9.38 吋（16:9），與簡報場合一致
- 字級：正文 ≥ 12.5pt，程式碼 20pt（過長自動折行）
- 每頁都有講者備忘；備忘格式為「重點說明 ＋【適用範圍】」
- 深色程式碼區塊：Consolas；淺色版面：微軟正黑體

## 內容來源與維護

教材的**唯一真實來源**是 `work/spec/*.json`（每章一份，記錄每個形狀的座標、填色、字級與文字）。

```powershell
# 重建全部章節
python work/build.py all

# 只重建某一章
python work/build.py 05

# 比對「JSON 規格」與「現有檔案」的差異（可加 --apply 回寫文字）
python work/snap_diff.py 05
```

若直接在 PowerPoint 修改並要保留版面，改完後重新擷取該章規格：

```powershell
python work/extract_spec.py "deliver_beginner/05_....pptx" "work/spec/05.json"
```

## 版本與備份

| 位置 | 內容 |
|---|---|
| `archive/legacy_v1/` | 舊版 10 份（無 `_v2` 後綴），僅供對照，勿在課堂使用 |
| `archive/layout-20261128-1632/` | 2026-11-28 版面大改（18pt→20pt）前的 21 份簡報 |
| git tag `backup-before-layout-20261128-1632` | 同上，可用 `git checkout` 取回 |
| `work/content/ch0*.py` | 語意模組（內容資料，目前未用於建置，保留作大規模重排的備援） |

## 授權提醒

Standard Edition 2 上限為 **2 socket／16 執行緒**；教材內所有效能調校手法均以 SE2 可用功能為範圍（不含 Partitioning、Diagnostics Pack 等 EE 專屬功能）。
