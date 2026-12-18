# out/ を画像込みの1つのHTMLにまとめる: python3 make_single.py out 出力.html
import sys,re,base64,os,json
out,dst=sys.argv[1],sys.argv[2]
pub='--public' in sys.argv
js=open(f'{out}/assets/index-FoI9Bhlr.js').read()
css=open(f'{out}/assets/index-tCak8nVF.css').read()
html=open(f'{out}/index.html').read()
def uri(p):
    ext=p.rsplit('.',1)[1]; mt={'jpg':'image/jpeg','png':'image/png','svg':'image/svg+xml'}[ext]
    return f'data:{mt};base64,'+base64.b64encode(open(p,'rb').read()).decode()
imgs={f'images/{f}':uri(f'{out}/images/{f}') for f in sorted(os.listdir(f'{out}/images'))}
n0=js.count('`${ct}images/')
js=re.sub(r'`\$\{ct\}images/([^`]*)`',r'__IMG[`images/\1`]',js)
assert '${ct}images/' not in js and n0>0
css=re.sub(r'url\(\.\./(images/[^)]*)\)',lambda m:f'url({imgs[m.group(1)]})',css)
assert '../images' not in css
assert '</script' not in js.lower()
html=re.sub(r'<script type="module"[^>]*></script>','',html)
html=re.sub(r'<link rel="stylesheet"[^>]*>',lambda m:'<style>'+css+'</style>',html)
html=html.replace('<link rel="icon" href="./favicon.svg">',f'<link rel="icon" href="{uri(out+"/favicon.svg")}">')
boot=('<style>header.topbar{display:none!important}</style><script>window.__PUBONLY=1</script>' if pub else '')
sysm='--system' in sys.argv
if sysm:
    # システム画面だけの版：公開サイト（TOP・LP）への入口をすべて画面一覧に向ける
    def rp(a,b):
        global js
        assert js.count(a)==1,(a,js.count(a)); js=js.replace(a,b)
    rp("children:`公開サイト`}),","children:`公開サイト`}).props&&null,")
    rp("let f=x=>{r(x.detail+`#`+Date.now()),t(`overview`)","let f=x=>{if(String(x.detail).split(`#`)[0]===`talent`){t(`gallery`),window.scrollTo(0,0);return}r(x.detail+`#`+Date.now()),t(`overview`)")
    rp(".includes(n)?n:`top`),",".includes(n)?n:`top`),__sysTop=(0,w.useEffect)(()=>{if(v===`top`)window.dispatchEvent(new CustomEvent(`ag-open`,{detail:`talent`}))},[v]),")
    rp("[`talent`,`client`,`deal`,`inquiry`,`apply`,`apply2`,`apply3`,`sent`,`mail`,`setpw`,`pwdone`,`login`].map(","[`client`,`deal`,`login`,`apply`,`apply2`,`apply3`,`sent`,`mail`,`setpw`,`pwdone`].map(")
    rp("r=12+Object.keys(ht)","r=10+Object.keys(ht)")
    rp("`公開ページ 12`","`ログイン不要のページ 10`")
    rp("`公開ページ（未ログイン）`","`企業のページ・タレント登録（ログイン不要）`")
    rp("label:`公開ページ`,","label:`ログイン不要`,")
    rp("`芸能事務所AI（仮称）の画面設計案 全`","`クリアマネージャーのシステム画面 全`")
    rp("children:`DESIGN OVERVIEW`","children:`SYSTEM SCREENS`")
    boot+='<style>.ag-nav .ag-links,.ag-back,.ag-footer,.ad-public{display:none!important}.ag-nav .ag-logo{pointer-events:none}</style>'
    html=html.replace('<title>クリアマネージャー（β）','<title>クリアマネージャー システム画面（試作）')

if pub:
    a='function Yt(){let[e,t]=(0,w.useState)(`gallery`)'
    assert js.count(a)==1
    js=js.replace(a,'function Yt(){let[e,t]=(0,w.useState)(window.__PUBONLY?`overview`:`gallery`)')
html=html.replace('</body>',boot+'<script>window.__IMG='+json.dumps(imgs)+'</script>\n<script type="module">'+js+'</script>\n</body>')
open(dst,'w').write(html)
print(dst, round(os.path.getsize(dst)/1e6,1),'MB', 'img refs',n0)
