# -*- coding: utf-8 -*-
"""Oracle Database 19c Standard Edition 2 安裝教學（風格參考第 1 章）。

    python work/build_install.py

輸出 deliver_install/Oracle_19c_SE_安裝教學.pptx
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "deckkit"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from pptx import Presentation
from pptx.util import Inches

import install_kit as K

OUT = os.path.join(os.path.dirname(HERE), "deliver_install",
                   "Oracle_19c_SE_安裝教學.pptx")

ANSI = K.ACCENT

# ---------------------------------------------------------------- 投影片內容
PAGES = []


def page(fn):
    PAGES.append(fn)
    return fn


@page
def p01(prs, no):
    K.cover(prs)


@page
def p02(prs, no):
    K.agenda(prs, no)


@page
def p03(prs, no):
    K.bullets_page(
        prs, no, "前置 1／4", K.BLUE, "安裝前必須先確認的四件事",
        "這四項沒過，後面精靈會在「Prerequisite Checks」卡住，重跑很浪費時間。",
        [("版本與授權", "19c 的 SE2 只支援 2 socket／16 執行緒；超額要改 EE 或縮 VM。"),
         ("作業系統版本", "Oracle Linux／RHEL 7.6+ 或 8.x；核心 3.10／4.18 以上。"),
         ("磁碟與 swap", "軟體約 10 GB、資料庫約 8 GB；swap 建議 ≥ 記憶體一半。"),
         ("主機名稱解析", "hostname 要能被 /etc/hosts 解析；寫死 IP 會讓 listener 綁錯介面。")],
        note="SE2 的授權是用「socket 數」算，不是 CPU 核數；VM 環境要留意實體核心綁定。")


@page
def p04(prs, no):
    K.table_page(
        prs, no, "前置 2／4", K.BLUE, "作業系統檢查與核心參數",
        "以下數值可用 sysctl 立即生效，並寫進 /etc/sysctl.d/99-oracle.conf 永久保存。",
        ["項目", "建議值（19c）", "怎麼確認"],
        [["shmmax", "≥ 實體記憶體一半（bytes）", "sysctl kernel.shmmax"],
         ["shmall", "≥ shmmax / 4096", "sysctl kernel.shmall"],
         ["semaphores", "kernel.sem = 250 32000 100 128", "sysctl kernel.sem"],
         ["file-max", "6815744", "sysctl fs.file-max"],
         ["ulimit nofile", "oracle 帳號 1024 以上（建議 65536）", "su - oracle -c 'ulimit -a'"],
         ["套件", "oracle-database-preinstall-19c", "rpm -q oracle-database-preinstall-19c"]],
        [2.2, 5.4, 7.6])


@page
def p05(prs, no):
    K.code_page(
        prs, no, "前置 3／4", K.BLUE, "建立 oracle 帳號、群組與目錄",
        "用 preinstall 套件建帳號最省事；目錄權限一定要給對，否則安裝到一半才失敗。",
        ["# 1) 帳號與群組（preinstall 會一併處理）",
         "groupadd -g 54321 oinstall",
         "groupadd -g 54322 dba",
         "useradd -u 54321 -g oinstall -G dba oracle",
         "",
         "# 2) 目錄結構",
         "mkdir -p /u01/app/oracle/product/19.0.0/dbhome_1",
         "chown -R oracle:oinstall /u01",
         "chmod -R 775 /u01"],
        "為什麼權限先設",
        "ORACLE_HOME 的上層若沒有 oinstall 權限，unzip 會中途失敗；"
        "而且修好權限後必須整個重解壓，不能只補檔。")


@page
def p06(prs, no):
    K.code_page(
        prs, no, "前置 4／4", K.BLUE, "下載、解壓與啟動安裝程式",
        "18c 之後不再需要先解壓到暫存目錄：zip 直接解到 ORACLE_HOME 就是安裝檔。",
        ["cd /u01/app/oracle/product/19.0.0/dbhome_1",
         "unzip -q /tmp/LINUX.X64_193000_db_home.zip",
         "",
         "# 確認解壓內容",
         "ls | head",
         "",
         "# 啟動安裝程式（用 oracle 身分，不要用 root）",
         "./runInstaller"],
        "版本怎麼選",
        "19.3 是基準版，之後要上 RU（Release Update）。"
        "安裝完用 opatch lspatches 確認 Patch 編號，不要停在 19.3。")


@page
def p07(prs, no):
    K.step_page(
        prs, no, "安裝 1／8", K.BLUE, "Configuration Option：選 Software Only",
        "這一步決定精靈要不要順便建資料庫。我們要自己用 DBCA 建，所以選 Software Only。",
        [("Create and configure a single instance database", None),
         ("Set up software only", "只安裝軟體，資料庫稍後用 DBCA 建立"),
         ("Upgrade an existing database", None)],
        1,
        [("選 Set up software only", "不要讓 OUI 幫你建庫；否則 CDB／PDB 的命名與磁碟配置會綁死。"),
         ("按 Next", "畫面下方的 Next 才會亮起，選項沒點到時是灰的。"),
         ("為什麼不用典型安裝", "典型安裝會用預設值建庫，事後改 PDB 名稱很麻煩。")],
        note="如果這台機器要跑多個資料庫，選 Software Only 更是唯一合理的選擇。",
        wizard_title="Select Configuration Option")


@page
def p08(prs, no):
    K.step_page(
        prs, no, "安裝 2／8", K.BLUE, "System Class 與安裝類型",
        "Server class 會保留完整選項；Grid 選項要選 Single instance。",
        [("Desktop class", "簡化選項，適合筆電"),
         ("Server class", "完整選項，正式環境用這個"),
         ("Single instance database installation", "單一實例"),
         ("Oracle Real Application Clusters", "RAC 叢集")],
        1,
        [("System Class 選 Server class", "Desktop class 會隱藏群組與 root.sh 選項。"),
         ("Grid Installation Options 選 Single instance", "SE2 不支援 RAC，選錯後面會擋。"),
         ("按 Next", "這兩個畫面在 19c 是連續的兩頁，別在第三頁按 Back 亂跳。")],
        note="SE2 沒有 RAC；如果這台將來要 RAC，得先有 EE 授權。",
        wizard_title="Select System Class")


@page
def p09(prs, no):
    K.step_page(
        prs, no, "安裝 3／8", K.BLUE, "Install Type：選 Standard Edition 2",
        "這是最容易被忽略、也最貴的一步——選錯就是 EE 授權。",
        [("Enterprise Edition", "需 EE 授權"),
         ("Standard Edition 2", "2 socket／16 執行緒上限"),
         ("Personal Edition", "僅開發測試"),
         ("Oracle Database Free", "23ai 之後才有")],
        1,
        [("選 Standard Edition 2", "授權與功能都以這裡為準，裝完不能改。"),
         ("確認元件清單", "SE2 不含 Partitioning、Diagnostics Pack，課程後面的調校手法要避開。"),
         ("按 Next", "選 EE 會多出很多選項，畫面長得明顯不一樣，可藉此回頭確認。")],
        note="裝錯版本只能整個移除重裝（deinstall），不會有升級路徑。",
        wizard_title="Select Install Type")


@page
def p10(prs, no):
    K.step_page(
        prs, no, "安裝 4／8", K.BLUE, "Oracle Home User 與安裝路徑",
        "Oracle Home User 用既有的 oracle 帳號；路徑建議統一為 /u01/app/oracle。",
        [("Use an existing user（oracle）", "沿用系統上的 oracle 帳號"),
         ("Create a new user", "由安裝程式建新帳號"),
         ("Use the Windows Built-in Account", "僅 Windows 平台")],
        0,
        [("Oracle Home User 選既有的 oracle", "用新建帳號會讓後續 sqlplus／rman 權限變複雜。"),
         ("Oracle base 填 /u01/app/oracle", "DBCA 會在這裡長出 oradata、admin、fast_recovery_area。"),
         ("Software location 確認結尾是 dbhome_1", "之後 PATH 直接指到這個目錄。")],
        note="兩個路徑不要放同一個資料夾層級，否則升級時無法並存兩個 ORACLE_HOME。",
        wizard_title="Specify Oracle Home User")


@page
def p11(prs, no):
    K.step_page(
        prs, no, "安裝 5／8", K.BLUE, "Operating System Groups 與 root 腳本",
        "群組決定誰能用 SYSDBA／SYSOPER；root 腳本決定安裝後會不會自動收尾。",
        [("OSDBA：dba", "可用 SYSDBA 登入"),
         ("OSOPER：oper", "可用 SYSOPER 登入"),
         ("OSBACKUPDBA／OSDGDBA／OSKMDBA", "備份、Data Guard、加密金鑰管理"),
         ("Automatically run configuration scripts", "需要 root 或 sudo")],
        3,
        [("OSDBA 選 dba", "這是最高權限群組，只給需要 SYSDBA 的人。"),
         ("其餘群組留空或指定", "SE2 用不到 Data Guard，但留著不影響。"),
         ("root 腳本可勾可不勾", "勾了要輸入 root 密碼或設定 sudo；不勾就得稍後手動跑 root.sh。")],
        note="正式環境建議「不勾」，由 DBA 在變更窗口手動執行 root.sh，才知道改了什麼。",
        wizard_title="Specify Operating System Groups")


@page
def p12(prs, no):
    K.step_page(
        prs, no, "安裝 6／8", K.BLUE, "Prerequisite Checks：警告怎麼看",
        "這個畫面幾乎一定會出現黃色警告，重點是分辨「可忽略」與「必須修」。",
        [("INS-13001 environment not supported", "OS 版本未被認證，可忽略"),
         ("PRVF-7531 swap 不足", "必須加 swap"),
         ("Package missing", "必須補裝（oracle-database-preinstall-19c）"),
         ("SELinux Enforcing", "建議改 Permissive")],
        None,
        [("先看顏色", "黃色警告可以勾 Ignore All 繼續；紅色錯誤不能跳過。"),
         ("swap 與套件一定要修", "這兩項會讓安裝後 instance 起不來，不要僥倖。"),
         ("記錄你忽略了什麼", "日後出問題時，這份清單是第一條線索。")],
        note="忽略清單會在 $ORACLE_HOME/cfgtoollogs 留下紀錄，可以事後回查。",
        wizard_title="Perform Prerequisite Checks")


@page
def p13(prs, no):
    K.step_page(
        prs, no, "安裝 7／8", K.BLUE, "Summary 與 Install Product",
        "Summary 是最後一道防線：把 SE2、路徑、群組三個關鍵值再核對一次。",
        [("Install Type", "Standard Edition 2"),
         ("Oracle base", "/u01/app/oracle"),
         ("Database edition", "SE2（不含 Partitioning）"),
         ("Install Product", "進度 0 → 100%")],
        None,
        [("逐項核對三個值", "版本、base、OSDBA 群組；錯了就按 Back 改。"),
         ("按 Install 開始", "過程中不要關 terminal，也不要動 /u01 的權限。"),
         ("進度到 100% 會跳出 root.sh 提示", "先別關視窗，那是下一步要用的。")],
        note="安裝日誌在 $ORACLE_HOME/cfgtoollogs/oui，失敗時看最後 50 行最快。",
        wizard_title="Summary", mode="form")


@page
def p14(prs, no):
    K.code_page(
        prs, no, "安裝 8／8", K.BLUE, "Finish：執行 root.sh 並驗證",
        "root.sh 會建立 /etc/oratab、設定 oraInst.loc 並把權限補齊。",
        ["# 1) 用 root 執行（在另一個視窗，保持安裝畫面開著）",
         "export ORACLE_HOME=/u01/app/oracle/product/19.0.0/dbhome_1",
         "/u01/app/oracle/product/19.0.0/dbhome_1/root.sh",
         "",
         "# 2) 切回 oracle，寫入環境變數",
         "echo 'export ORACLE_HOME=/u01/app/oracle/product/19.0.0/dbhome_1' >> ~/.bash_profile",
         "echo 'export PATH=$ORACLE_HOME/bin:$PATH' >> ~/.bash_profile",
         "source ~/.bash_profile"],
        "裝完先別急著建庫",
        "先確認 sqlplus -v 顯示 19.0.0.0.0，代表軟體層沒問題；"
        "之後 DBCA 出錯才不會被誤判為安裝失敗。")


@page
def p15(prs, no):
    K.code_page(
        prs, no, "安裝後檢查", K.BLUE, "驗證軟體安裝與 Patch 狀態",
        "軟體裝好只是起點；19.3 之後要上 RU，否則連線與功能都可能踩到已知問題。",
        ["sqlplus -v",
         "opatch lspatches",
         "opatch lsinventory | head -20",
         "",
         "ls -l $ORACLE_HOME/root.sh",
         "cat /etc/oratab"],
        "檢查重點",
        "1. sqlplus -v 是 19.0.0.0.0\n"
        "2. opatch lspatches 至少要有 19.x 的 RU\n"
        "3. /etc/oratab 尚未有資料庫是正常的（還沒建庫）")


@page
def p16(prs, no):
    K.concept_page(
        prs, no, "DBCA 1／7", K.TEAL, "CDB 與 PDB：先搞懂名詞再按下一步",
        "19c 的 DBCA 預設就是建 CDB；一個 CDB 裡可以有多個 PDB，各自獨立。",
        [("CDB（容器資料庫）", "整個執行個體與資料檔的容器，SID 例如 orcl"),
         ("PDB（可插拔資料庫）", "應用實際連線的資料庫，例如 orclpdb1"),
         ("CDB$ROOT", "系統層；建使用者要在 PDB 裡做，不是這裡"),
         ("服務名（Service Name）", "連線字串用的是 PDB 的服務名，不是 SID")],
        note="常見誤解：以為連 orcl 就是連到應用資料庫。\n\n"
             "在 CDB 架構下，orcl 是容器；應用要連 orclpdb1。")


@page
def p17(prs, no):
    K.step_page(
        prs, no, "DBCA 2／7", K.TEAL, "Database Operation 與 Creation Mode",
        "第一次建庫選 Create database ＋ Advanced configuration。",
        [("Create database", "建立新資料庫"),
         ("Configure an existing database", "改設定"),
         ("Typical configuration", "全用預設值"),
         ("Advanced configuration", "可指定記憶體、字元集、PDB")],
        1,
        [("Database Operation 選 Create database", "不要用 Configure，那會改到現有庫。"),
         ("Creation Mode 選 Advanced configuration", "Typical 不讓你指定 PDB 名稱與字元集。"),
         ("按 Next", "之後每一步都會多問一些細節，屬正常。")],
        win_title="Database Configuration Assistant",
        wizard_title="Select Database Operation")


@page
def p18(prs, no):
    K.step_page(
        prs, no, "DBCA 3／7", K.TEAL, "Database Identifiers：CDB 與 PDB 命名",
        "這頁的三個欄位會決定之後所有連線字串，命名要一次定好。",
        [("Global database name", "orcl"),
         ("SID", "orcl"),
         ("Create as Container database", "✓ 已勾選"),
         ("PDB name", "orclpdb1"),
         ("Number of PDBs", "1")],
        None,
        [("Global database name 填 orcl", "名稱之後出現在 tnsnames.ora 的別名與服務名。"),
         ("一定要勾 Create as Container database", "不勾就是傳統 non-CDB，20c 之後沒有這條路。"),
         ("PDB name 填 orclpdb1", "數目選 1；之後可用 CREATE PLUGGABLE DATABASE 再加。")],
        win_title="Database Configuration Assistant",
        wizard_title="Database Identifiers",
        mode="form")


@page
def p19(prs, no):
    K.step_page(
        prs, no, "DBCA 4／7", K.TEAL, "Storage 與 Fast Recovery Area",
        "File system 最單純；FRA 建議指定，之後 RMAN 備份直接放這裡。",
        [("File system", "/u01/app/oracle/oradata"),
         ("Automatic Storage Management（ASM）", "需先有 ASM 磁碟群組"),
         ("Specify Fast Recovery Area", "/u01/app/oracle/fast_recovery_area"),
         ("FRA size：20 GB", "依資料量調整")],
        0,
        [("Storage Option 選 File system", "SE2 教學環境不需要 ASM。"),
         ("勾選 Specify Fast Recovery Area", "不指定就得自己管歸檔日誌位置。"),
         ("FRA 大小給 20 GB 以上", "太小會讓歸檔卡住，資料庫直接停擺。")],
        win_title="Database Configuration Assistant")


@page
def p20(prs, no):
    K.step_page(
        prs, no, "DBCA 5／7", K.TEAL, "記憶體、字元集與樣本結構",
        "記憶體先給 SGA 2 GB；字元集一律 AL32UTF8，不要用預設的 WE8MSWIN1252。",
        [("Memory：Use Automatic Shared Memory Management", "SGA 2 GB、PGA 512 MB"),
         ("Character set：AL32UTF8", "Unicode，唯一正確答案"),
         ("Sample schemas", "教學可勾，正式環境不勾"),
         ("Custom scripts", "不需要")],
        1,
        [("Memory 依主機大小給", "VM 8 GB 記憶體時，SGA 2 GB 是安全值。"),
         ("Character set 選 AL32UTF8", "建庫後改字元集非常麻煩，這步不能錯。"),
         ("正式環境不要勾 Sample schemas", "會多出 HR、OE 等帳號與範例表。")],
        win_title="Database Configuration Assistant")


@page
def p21(prs, no):
    K.step_page(
        prs, no, "DBCA 6／7", K.TEAL, "Management Options 與密碼",
        "EM Express 可以不開；密碼要符合複雜度，否則建庫會失敗在最後一步。",
        [("Register with Enterprise Manager（Cloud Control）", "不需要"),
         ("Configure Enterprise Manager（EM Express）", "可選，預設 5500 埠"),
         ("SYS / SYSTEM 密碼", "至少 8 碼、含大小寫與數字"),
         ("Create database / Save as template", "第一次選 Create database")],
        1,
        [("Management Options 可全不勾", "教學環境少一個服務要顧；要 EM Express 再開。"),
         ("密碼不要用 oracle", "19c 預設密碼驗證會擋掉太簡單的密碼。"),
         ("最後選 Create database", "Save as template 只是存樣板，不會真的建庫。")],
        win_title="Database Configuration Assistant")


@page
def p22(prs, no):
    K.step_page(
        prs, no, "DBCA 7／7", K.TEAL, "Summary 與完成畫面",
        "Summary 再核對一次 PDB 名稱與字元集；建立時間約 15–25 分鐘。",
        [("CDB 名稱", "orcl"),
         ("PDB 名稱", "orclpdb1"),
         ("Character set", "AL32UTF8"),
         ("建立時間", "約 15–25 分鐘")],
        None,
        [("按 Finish 前看一眼 Summary", "PDB 名稱錯了要在這裡回頭，不然得重建。"),
         ("建立中不要中斷", "中斷會留下半殘的資料檔，得手動清 oradata。"),
         ("完成後記下連線資訊", "EM Express 埠、PDB 服務名 orclpdb1。")],
        buttons=("Back", "Finish", "Cancel"),
        win_title="Database Configuration Assistant",
        wizard_title="Summary", mode="form")


@page
def p23(prs, no):
    K.code_page(
        prs, no, "TNS 1／3", K.AMBER, "listener.ora 與 tnsnames.ora",
        "DBCA 建庫時已經順手建好 listener 與服務；這裡先確認，再依需求調整。",
        ["cd $ORACLE_HOME/network/admin",
         "ls -l",
         "",
         "# listener.ora（DBCA 產生的典型內容）",
         "LISTENER = (DESCRIPTION_LIST = (DESCRIPTION =",
         "  (ADDRESS=(PROTOCOL=TCP)(HOST=dbhost)(PORT=1521))))",
         "",
         "# tnsnames.ora",
         "ORCLPDB1 = (DESCRIPTION = (ADDRESS=(PROTOCOL=TCP)(HOST=dbhost)(PORT=1521))",
         "  (CONNECT_DATA=(SERVICE_NAME=orclpdb1)))"],
        "兩個檔案的差別",
        "listener.ora 管「接收端」：監聽哪個位址、哪些服務。\n"
        "tnsnames.ora 管「發送端」：用戶端連線時用的別名對照。")


@page
def p24(prs, no):
    K.code_page(
        prs, no, "TNS 2／3", K.AMBER, "sqlnet.ora 與解析順序",
        "解析順序決定「同樣一個別名」會不會被 EZCONNECT 搶先解讀。",
        ["# sqlnet.ora",
         "NAMES.DIRECTORY_PATH = (TNSNAMES, EZCONNECT)",
         "",
         "# 重新載入設定（改設定檔後）",
         "lsnrctl reload",
         "",
         "# 確認監聽與服務註冊",
         "lsnrctl status",
         "lsnrctl services"],
        "順序很重要",
        "TNSNAMES 放前面，才會先查 tnsnames.ora。\n"
        "若只寫 EZCONNECT，tnsnames.ora 等於沒作用，別名一改就找不到。")


@page
def p25(prs, no):
    K.code_page(
        prs, no, "TNS 3／3", K.AMBER, "連線驗證：解析、註冊、登入",
        "三層依序驗：tnsping 看解析、lsnrctl services 看註冊、sqlplus 看登入。",
        ["tnsping ORCLPDB1",
         "",
         "sqlplus system@ORCLPDB1",
         "",
         "sqlplus / as sysdba",
         "SQL> show pdbs",
         "SQL> alter session set container = orclpdb1;"],
        "判讀重點",
        "tnsping 成功只代表 listener 有回應，不代表服務已註冊。\n"
        "show pdbs 要看到 orclpdb1 是 READ WRITE。")


@page
def p26(prs, no):
    K.table_page(
        prs, no, "疑難排解", K.VIOLET, "常見錯誤與對應處理",
        "以下六個佔安裝與連線問題的九成，先照這張表查再往下挖。",
        ["錯誤訊息", "真正原因", "處理方式"],
        [["ORA-12541: TNS:no listener", "監聽沒起或位址綁錯", "lsnrctl status；確認 HOST 可解析"],
         ["ORA-12514: service not registered", "PDB 未開啟或服務沒註冊", "show pdbs；alter pluggable database open"],
         ["ORA-12505: SID not found", "tnsnames 寫成 SID 而非 SERVICE_NAME", "改 CONNECT_DATA 的 SERVICE_NAME"],
         ["ORA-01017: invalid username/password", "密碼大小寫或別名指向錯的庫", "確認 @ 後的別名與 PDB"],
         ["INS-13001 環境未認證", "OS 版本不在認證清單", "可忽略（勾 Ignore）"],
         ["PRVF-7531 swap 不足", "swap 小於建議值", "加 swap 後重跑檢查"]],
        [5.6, 4.6, 5.9])


@page
def p27(prs, no):
    K.bullets_page(
        prs, no, "收尾", K.VIOLET, "建置完成的驗收清單",
        "這十項都能通過，代表這台機器可以交給應用了。",
        [("軟體層", "sqlplus -v 為 19.0.0.0.0；opatch lspatches 有 RU"),
         ("資料庫層", "show pdbs 顯示 orclpdb1 為 READ WRITE"),
         ("連線層", "tnsping／sqlplus system@ORCLPDB1 皆成功"),
         ("服務層", "lsnrctl services 看得到 orclpdb1"),
         ("備份層", "RMAN 可連線且 FRA 有空間")],
        note="建議把這五項寫成開機後檢查腳本，重開機就能一鍵確認。")


@page
def p28(prs, no):
    s = K.new_slide(prs)
    K.chrome(s, "參考資料", ANSI, "官方文件與延伸閱讀",
             "安裝步驟以 19c 官方文件為準；版本差異請對照你的 RU。", no)
    refs = [
        "1.  Database Installation Guide for Linux (19c) — Oracle 官方安裝手冊",
        "2.  Oracle Database 2 Day DBA (19c) — DBCA 建庫與日常管理",
        "3.  Oracle Net Services Administrator's Guide — listener／tnsnames 設定",
        "4.  Oracle Database Licensing Information — SE2 授權範圍",
        "5.  My Oracle Support：19c 安裝常見錯誤（INS／PRVF／ORA-125xx）",
    ]
    y = K.BODY_TOP + 0.10
    for r in refs:
        K.text(s, K.LEFT + 0.30, y, K.CW - 0.6, 0.42, r, 20.0, K.INK, line=1.20)
        y += 0.86
    K.box(s, K.LEFT, K.BODY_BOT - 0.70, K.CW, 0.70, radius=0.06, fill=K.DARK)
    K.text(s, K.LEFT + 0.28, K.BODY_BOT - 0.60, K.CW - 0.56, 0.50,
           "本教材的畫面為示意重繪，實際精靈字句可能因 RU 版本略有差異。",
           17.0, "CBD5E1")
    K.simple_note(s, "畫面示意以 19c（19.3）Linux 版為準；不同 RU 的按鈕位置與字句可能微調。")


# ---------------------------------------------------------------- build
def main():
    K.TOTAL = len(PAGES)
    prs = Presentation()
    prs.slide_width = Inches(K.SLIDE_W)
    prs.slide_height = Inches(K.SLIDE_H)
    for i, fn in enumerate(PAGES, start=1):
        fn(prs, i)
    notes = ['封面。整份教材的目標：讓學員能在 Linux 上完成 19c SE2 的 Software Only 安裝、用 DBCA 建 CDB＋1 個 PDB，並用 TNS 連上。\\n【適用範圍】Oracle Database 19c Standard Edition 2（Linux x86-64）。', '課程地圖。四段流程對應四個實作段落，建議照順序做，不要跳過前置檢查。', '前置檢查。SE2 的授權上限是 2 socket／16 執行緒，這條決定機器規格，先確認再開工。', '核心參數。數值以 oracle-database-preinstall-19c 為基準；套件裝了通常這頁都已經幫你設好。', '帳號與目錄。目錄權限沒給對是最常見的「裝到一半失敗」，ORACLE_HOME 上層要給 oinstall。', '解壓與啟動。18c 起 zip 直接解到 ORACLE_HOME，不需要額外的 stage 目錄。', '精靈第 1 步：Configuration Option。選 Set up software only，讓 DBCA 負責建庫。', '精靈第 2 步：System Class 與 Grid 選項。Server class ＋ Single instance，SE2 不支援 RAC。', '精靈第 3 步：Install Type。選 Standard Edition 2，選錯等於買錯授權，且無法改。', '精靈第 4 步：Oracle Home User 與路徑。沿用 oracle 帳號，base 與 home 分兩層。', '精靈第 5 步：作業系統群組與 root 腳本。正式環境建議稍後手動跑 root.sh。', '精靈第 6 步：Prerequisite Checks。黃色可忽略、紅色必須修；swap 與套件一定要處理。', '精靈第 7 步：Summary 與安裝進度。核對版本、base、群組三個值再按 Install。', '精靈第 8 步：Finish 與 root.sh。root.sh 會建 oratab、補權限；跑完再設環境變數。', '安裝後檢查。sqlplus -v 與 opatch lspatches 兩項就能確認軟體層與 RU 狀態。', 'CDB 與 PDB 概念。這頁沒搞懂，後面 DBCA 的欄位就會亂填。\\n【適用範圍】19c 多租戶架構。', 'DBCA 第 1–2 步：操作與模式。Create database ＋ Advanced configuration。', 'DBCA 第 3 步：識別碼。CDB 名稱與 PDB 名稱一旦決定，後面所有連線字串都跟著它。', 'DBCA 第 4 步：儲存與 FRA。FRA 建議指定，RMAN 備份直接放這裡。', 'DBCA 第 5 步：記憶體與字元集。字元集選 AL32UTF8，建庫後改非常麻煩。', 'DBCA 第 6 步：管理選項與密碼。密碼要符複雜度，否則會失敗在最後一步。', 'DBCA 第 7 步：Summary 與完成。建立時間約 15–25 分鐘，完成後記下 PDB 服務名。', 'TNS 1：listener.ora 與 tnsnames.ora。一個管接收、一個管發送，別混在一起看。', 'TNS 2：sqlnet.ora 與解析順序。TNSNAMES 要放在 EZCONNECT 前面，別名才會生效。', 'TNS 3：連線驗證。tnsping → lsnrctl services → sqlplus，三層依序確認。', '疑難排解。這六個錯誤涵蓋九成狀況；先看錯誤碼對應的原因欄。', '驗收清單。五項都通過才交給應用；建議寫成開機後檢查腳本。', '參考資料。畫面為示意重繪，實際字句以你的 RU 版本為準。']
    for i, txt in enumerate(notes, start=1):
        tf = prs.slides[i - 1].notes_slide.notes_text_frame
        tf.text = txt.replace("\\n", "\n")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    prs.save(OUT)
    print("已產生 %s（%d 頁）" % (OUT, len(PAGES)))


if __name__ == "__main__":
    main()
