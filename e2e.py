import asyncio
from playwright.async_api import async_playwright
TB='header.topbar >> nth=0 >> .role-switch'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); errs=[]
    pg=await b.new_page(viewport={'width':1440,'height':900}); pg.on('pageerror',lambda e: errs.append(str(e)))
    async def shot(n): await pg.wait_for_timeout(500); await pg.screenshot(path=f'e_{n}.png')
    async def head():
        l=pg.locator('.page-head h1, .ag-page-head h1'); return await l.first.inner_text() if await l.count() else '-'
    await pg.goto('http://localhost:8002/'); await pg.wait_for_timeout(1200)
    print('legend:',(await pg.locator('.gallery-legend').inner_text()).replace('\n',' | '))
    # TOP
    await pg.click(f'{TB} >> text=公開サイト'); await pg.wait_for_timeout(1500)
    print('nav:', (await pg.locator('.ag-links').inner_text()).replace('\n',' '))
    # talent home link card -> client form
    await pg.click(f'{TB} >> text=タレント'); await pg.wait_for_timeout(600); await shot('t_home')
    print('linkcard:', await pg.locator('.tg-linkcard strong').inner_text())
    await pg.click('.tg-linkcard >> text=企業側の画面を見る'); await pg.wait_for_timeout(1200)
    print('form head:', await head()); await shot('c_form')
    f=pg.locator('.ag-form')
    await pg.click('.ag-kind:has-text("Web動画")')
    for nm,val in [('title','冬の新商品 Web動画（30秒）'),('shoot','1月下旬の平日1日'),('place','都内スタジオ'),('media','YouTube広告・Instagram'),('term','公開から6か月'),('sec','自社サイトへの転載あり'),('comp','飲料カテゴリ・3か月'),('fee','150000'),('co','株式会社テスト飲料'),('person','山田 花子'),('mail','yamada@test.example.jp')]:
        await f.locator(f'input[name={nm}]').fill(val)
    await f.locator('textarea[name=body]').fill('衣装は私服2パターンでお願いします。'); await f.locator('.ag-check input').check()
    await pg.click('text=この内容で依頼する'); await pg.wait_for_timeout(600); print('sent:', await pg.locator('.ag-done h2').inner_text())
    await pg.click('.ag-mail-demo button'); await pg.wait_for_timeout(1000); await shot('c_deal1')
    print('deal status:', await pg.locator('.ag-deal-status strong').inner_text())
    # talent pre-OK
    await pg.click(f'{TB} >> text=タレント'); await pg.wait_for_timeout(500)
    await pg.click('.sidebar nav >> text=依頼一覧'); await pg.click('.tg-row >> nth=0'); await pg.wait_for_timeout(300)
    print('talent detail:', await head())
    await pg.click('text=この条件で受ける（事前OK）'); await pg.click('text=事前OKを送る'); await pg.wait_for_timeout(300)
    print('after preOK:', await pg.locator('.status-line').inner_text()); await shot('t_detail')
    # admin review
    await pg.click(f'{TB} >> text=運営'); await pg.wait_for_timeout(300)
    await pg.click('.ad-login-card form button.btn'); await pg.wait_for_timeout(200); await pg.keyboard.type('123456'); await pg.click('.ad-login-card form button.btn'); await pg.wait_for_timeout(500)
    await shot('a_dash')
    await pg.click('.sidebar nav >> text=案件管理'); await pg.click('button.ad-tr >> nth=0'); await pg.wait_for_timeout(300)
    print('admin case:', await head())
    await pg.click('text=審査OK・企業へ契約書を送付'); await pg.wait_for_timeout(300); print('admin status:', await pg.locator('.status-line').inner_text()); await shot('a_case')
    # client agrees
    await pg.evaluate("window.dispatchEvent(new CustomEvent('ag-open',{detail:'deal'}))"); await pg.wait_for_timeout(1000)
    print('deal status:', await pg.locator('.ag-deal-status strong').inner_text())
    await pg.click('.ag-deal-card-head .ag-link'); await pg.wait_for_timeout(300); await shot('c_deal_full'); await pg.click('.ag-deal-card-head .ag-link')
    await pg.locator('.ag-agree input[type=checkbox]').check(); await pg.click('text=同意して契約を締結する'); await pg.wait_for_timeout(500)
    print('deal status:', await pg.locator('.ag-deal-status strong').inner_text())
    await pg.fill('.ag-send input','撮影場所は渋谷のスタジオになりました。'); await pg.click('.ag-send button'); await pg.wait_for_timeout(1500); await shot('c_deal2')
    # talent agrees contract 2
    await pg.click(f'{TB} >> text=タレント'); await pg.wait_for_timeout(500); await pg.click('.sidebar nav >> text=ホーム'); await pg.wait_for_timeout(300)
    await pg.click('.tg-iv-home:has-text("契約書が届いています")'); await pg.wait_for_timeout(400); print('talent contract:', await head()); await shot('t_contract')
    await pg.click('text=契約書の全文'); await pg.wait_for_timeout(200); n=await pg.locator('.tg-clause').count(); print('clauses:',n); await pg.click('text=要約に戻る')
    await pg.locator('.tg-panel input[type=checkbox]').check(); await pg.click('.tg-panel button[type=submit]'); await pg.wait_for_timeout(400)
    print('record:', (await pg.locator('.tg-record').inner_text()).replace('\n',' | ')[:150])
    await pg.click('.sidebar nav >> text=メッセージ'); await pg.wait_for_timeout(300); print('threads:', await pg.locator('.tg-threads button').count())
    # admin billing -> payment
    await pg.click(f'{TB} >> text=運営'); await pg.wait_for_timeout(400)
    await pg.click('.sidebar nav >> text=案件管理'); await pg.click('button.ad-tr >> nth=0'); await pg.wait_for_timeout(300)
    for t in ['実施完了を記録・企業へ請求書を発行','企業からの入金を確認','タレントへの振込を申請']:
        await pg.click(f'text={t}'); await pg.wait_for_timeout(300)
    print('->', await head())
    await pg.click('.ad-pay >> nth=0 >> text=承認する'); await pg.wait_for_timeout(200); await pg.click('.ad-pay >> nth=0 >> text=振込を実行'); await pg.wait_for_timeout(300)
    await pg.click('.sidebar nav >> text=源泉徴収'); await pg.wait_for_timeout(300); await shot('a_tax')
    print('tax rows:', await pg.locator('button.ad-tr').count(), (await pg.locator('.ad-tax-sum').inner_text()).replace('\n',' '))
    await pg.click('.sidebar nav >> text=案件管理'); print('case0:', (await pg.locator('button.ad-tr').first.inner_text()).replace('\n',' | '))
    await pg.click('.sidebar nav >> text=お問い合わせ'); await pg.click('button.ad-tr >> nth=0'); print('->',await head())
    # talent money & profile consent
    await pg.click(f'{TB} >> text=タレント'); await pg.wait_for_timeout(400); await pg.click('.sidebar nav >> text=報酬・入金'); await pg.click('.tab-line >> text=振込済み'); print('paid rows:', await pg.locator('.tg-pay').count())
    await pg.click('.sidebar nav >> text=プロフィール編集'); await pg.click('.tg-consent .tg-toggle'); await pg.wait_for_timeout(200); print('consent:', await pg.locator('.tg-consent strong').inner_text(), await pg.locator('.tg-consent').get_attribute('class'))
    # deal page final
    await pg.evaluate("window.dispatchEvent(new CustomEvent('ag-open',{detail:'deal'}))"); await pg.wait_for_timeout(900); print('deal final:', await pg.locator('.ag-deal-status strong').inner_text()); await shot('c_deal3')
    # TOP full
    await pg.evaluate("window.dispatchEvent(new CustomEvent('ag-open',{detail:'talent'}))"); await pg.wait_for_timeout(1000)
    H=await pg.evaluate('document.body.scrollHeight')
    for y in range(0,H,400): await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(120)
    await pg.wait_for_timeout(1000); await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(300); await pg.screenshot(path='e_top.png',full_page=True)
    print('errors',errs[:3]); await b.close()
asyncio.run(main())
