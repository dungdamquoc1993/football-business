// Frame-accurate captions, rendered once per distinct pose in local Chromium.
const {chromium} = require(process.env.HOME + '/.local/share/video-workshop/node_modules/playwright');
const fs = require('node:fs');
const [, , dir, end] = process.argv;
const cues = [
  [0, 'Anh em nào mà|<b>chạy cánh</b>'],
  [36, 'hay là quen với cả|lối chơi <b>tốc độ</b>'],
  [81, 'thì nhất định là|phải có một đôi'],
  [118, '<small>WINBRO &nbsp; / &nbsp; TF</small><strong>F50 <b>HYPERFAST</b></strong>', 'name'],
  [175, 'Phần upper'],
  [196, '<b>Siêu mềm</b> và ôm chân'],
  [236, 'Phần đế cao su'],
  [260, '<b>Đàn hồi tốt</b>'],
  [290, 'Vô cùng <b>dẻo dai</b>'],
  [325, 'Nhìn chung là lên chân'],
  [361, 'rất <b>ấn tượng</b> anh em nhá!'],
  [406, ''],
  [411, 'Anh em ấn ngay|vào phần <b>giỏ hàng</b>'],
  [454, 'để đặt đôi <b>F50</b>|<b>Hyperfast</b> này nhá!'],
  [520, ''],
];
async function run() {
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({viewport:{width:1080,height:360}});
    await page.setContent(`<style>
    *{box-sizing:border-box}body{margin:0}
    main{width:970px;position:absolute;bottom:79px;left:23px;text-align:center;
      font:900 70px/1.16 "Helvetica Neue",Arial,sans-serif;letter-spacing:-1.9px;
      color:white;-webkit-text-stroke:12px #101819;paint-order:stroke fill;
      filter:drop-shadow(0px 5px 0px #081016) drop-shadow(0px 6px 9px #04121980);
      white-space:nowrap;transform-origin:50% 80%}
    b{color:#d2ff44;font-weight:900}
    span{display:inline-block}
    .name{bottom:65px;letter-spacing:-4px}
    strong{display:block;font:900 95px/1.04 "Helvetica Neue",Arial,sans-serif;transform:skew(-11deg)}
    small{display:inline-block;padding:7px 20px 6px 25px;font-size:35px;letter-spacing:4px;
      color:#101819;background:#d2ff44;transform:skew(-11deg);-webkit-text-stroke:0;margin-bottom:13px}
    </style><main></main>`);
    const path = f => dir+'/sub'+String(f).padStart(4,'0')+'.png';
    for (const [i,[start, html, kind]] of cues.entries()) {
      const stop = cues[i+1]?.[0] ?? Number(end);
      const scale = kind ? [.83,.93,1.015,1.03,1.014,1] : [1];
      for(let j=0;j<scale.length;j++){
        await page.evaluate(({html,kind,s})=>{
          const box=document.querySelector('main');
          box.className=kind ?? '';
          box.innerHTML=html.split('|').map(line=>'<span>'+line+'</span>').join('<br>');
          box.style.transform='';
          const width=Math.max(...Array.from(box.children, c=>c.offsetWidth),1);
          box.style.transform='scale('+s*Math.min(1,815/width)+')';
        }, {html,kind,s:scale[j]});
        await page.screenshot({path:path(start+j),omitBackground:true});
      }
      for(let f=start+scale.length;f<stop;f++)fs.linkSync(path(start+scale.length-1), path(f));
    }
  } finally {await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1});
