/* Optional asset authoring tool. Uses existing Playwright/Chrome; not needed to build the site. */
const {chromium} = require('playwright');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const assets = path.join(root, 'assets');
const logo = fs.readFileSync(path.join(assets, 'scouty-logo-charcoal.svg'), 'utf8');
const mark = fs.readFileSync(path.join(assets, 'scouty-mark-charcoal.svg'), 'utf8');
const variants = {
  ja: {label: 'SCOUTY サービス紹介', title: '中小企業のための<br>AI営業アシスタント。', sub: '見込み客のリサーチ・フォロー・返信管理', foot: '次のお客様との出会いは、ひとつの対話から。'},
  en: {label: 'THE SCOUTY PITCH', title: 'AI sales associate<br>for SMEs.', sub: 'Prospecting. Follow-ups. Reply tracking.', foot: 'Your next customer starts with a conversation.'},
  vi: {label: 'GIỚI THIỆU SCOUTY', title: 'Trợ lý kinh doanh AI<br>cho doanh nghiệp<br>nhỏ và vừa.', sub: 'Tìm khách. Theo dõi. Quản lý phản hồi.', foot: 'Khách hàng tiếp theo bắt đầu từ một cuộc trò chuyện.'},
  'zh-Hant': {label: 'SCOUTY 創業簡報', title: '中小企業的<br>AI 業務助理。', sub: '開發客戶・持續跟進・追蹤回覆', foot: '下一位客戶，從一次對話開始。'},
};
(async () => {
  const browser = await chromium.launch({headless: true, ...(process.env.CHROME_PATH ? {executablePath: process.env.CHROME_PATH} : {})});
  try {
    const page = await browser.newPage({viewport: {width: 1200, height: 630}, deviceScaleFactor: 1});
    for (const [lang, text] of Object.entries(variants)) {
      await page.setContent(`<!doctype html><html lang="${lang}"><meta charset="utf-8"><style>
      *{box-sizing:border-box}body{margin:0;width:1200px;height:630px;padding:48px 60px;background:#fafafa;color:#18181b;font-family:Arial,${lang === 'ja' ? '"Hiragino Kaku Gothic ProN","Yu Gothic","Meiryo"' : '"PingFang TC"'},sans-serif}
      header{height:58px;display:flex;align-items:center;justify-content:space-between}header svg{width:160px;height:52px}header span{font-size:18px;color:#62626b;letter-spacing:2px}
      main{height:374px;margin-top:28px;background:#18181b;color:#fafafa;border-radius:20px;padding:40px 46px;position:relative;overflow:hidden}
      h1{font-size:${lang === 'vi' ? '58' : '68'}px;line-height:1.08;letter-spacing:-2px;margin:0;position:relative;z-index:1;font-weight:600}p{font-size:24px;color:#d4d4d8;margin:25px 0 0;position:relative;z-index:1}
      .mark{position:absolute;right:28px;top:80px;width:220px;height:220px;opacity:.13}.mark svg{fill:#fafafa;width:100%;height:100%}
      footer{display:flex;align-items:center;justify-content:space-between;margin-top:30px;color:#62626b;font-size:18px}footer b{color:#18181b;font-size:22px;font-weight:600}
      </style><body><header>${logo}<span>${text.label}</span></header><main><h1>${text.title}</h1><p>${text.sub}</p><div class="mark">${mark}</div></main><footer><span>${text.foot}</span><b>scouty.to ↗</b></footer></body></html>`);
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({path: path.join(assets, `og-${lang}.png`)});
    }
    const icon = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><title>Scouty</title><rect width="48" height="48" rx="10" fill="#fafafa"/><g fill="#18181b" transform="translate(4 4)">${mark.replace(/<svg[^>]*>|<\/svg>|<title>.*?<\/title>/g, '')}</g></svg>`;
    fs.writeFileSync(path.join(assets, 'favicon.svg'), icon);
    for (const [size, name] of [[48, 'favicon-48.png'], [180, 'apple-touch-icon.png']]) {
      await page.setViewportSize({width: size, height: size});
      await page.setContent(`<style>html,body{margin:0;width:100%;height:100%}svg{display:block;width:100%;height:100%}</style>${icon}`);
      await page.screenshot({path: path.join(assets, name)});
    }
    console.log('Rendered four localized 1200×630 PNG previews and Scouty favicon assets');
  } finally {
    await browser.close();
  }
})().catch(error => {console.error(error); process.exit(1);});
