# Quantum-Electrodynamics

《Quantum Electrodynamics》第二版，Course of Theoretical Physics 第四冊。正文維持英文，重排為 A4 雙面版。請從 [main.tex](main.tex) 編譯。

## 閱讀與對照

- [全書](main.pdf) 的第 1 頁是 TikZ 封面，第 2 頁留白，第 3 頁起為原書。目錄與書籤使用新版頁碼。索引保留原書頁碼，點數字可跳至對應段落。
- 在完整工作目錄中開啟 [逐頁對照](compare.html)，可離線查掃描頁、節名、圖名或公式編號。左右方向鍵切換掃描頁，右欄可單獨翻閱新版。例子有 [Fig. 9](compare.html#276/222)、[式 (73.13)](compare.html#303/244) 與 [Fig. 24](compare.html#586/464)。
- [校對紀錄](PROOFREADING.md) 記載圖形重建、原版疑點與核對方式。可用試算表開啟 proof/ 下的 TSV。請把式號欄當文字匯入，避免 1.10 被當作 1.1。

## 編譯

在專案根目錄執行下列指令。測試使用 Tectonic 0.17.0。首次編譯可能需要連網下載字型與巨集套件。

    tectonic main.tex

只編譯第八章時執行下列指令，會產生 build/part-8.pdf。可將 8 換成 1 至 14，章號、節號和圖號沿用全書。單章的頁碼和註腳從頭計。

    python3 tools/chapter.py 8

全書編譯後可選用下列指令對照交付版的頁碼、式號、圖檔與連結。檢查工具使用 PyMuPDF 1.27.2.3。若改動版心或章節，原先的逐頁對照可能不再適用。

    python3 -m pip install PyMuPDF
    python3 tools/verify.py

## 檔案配置

- cover.tex 由原封面素材整合，主檔用 \include 載入。publication.tex、preface.tex、notation.tex 分別是書名與版權頁、序言和符號表。
- introduction.tex 為第 1 節，chapter1.tex 至 chapter14.tex 為第 2–144 節。每個原稿頁都有 Source PDF 註記，正文另有 \origpage 標記。index.tex 收錄書末索引。
- figures/ 每圖一檔。編號圖直接用 \input 引入。行內與公式圖由 diagram-styles.tex 的 \qedgraph 用 \input 引入。重編不必安裝繪圖套件或重新產生曲線資料。
- 原始碼壓縮檔包含編譯來源、工具、校對紀錄與五張 TSV。掃描原檔、兩套逐頁圖片及對照網頁留在工作目錄，無需用於編譯。
