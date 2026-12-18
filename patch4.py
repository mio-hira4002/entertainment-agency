# v29: システム画面の表記を公開サイトに合わせる（元のビルド側の文言）
import sys
jp=f'{sys.argv[1]}/assets/index-FoI9Bhlr.js'
s=open(jp).read()
for a,b in [('サービス手数料（20%）','システム手数料（20%）'),('className:`brand-symbol`,children:`M`}','className:`brand-symbol`,children:`C`}')]:
    assert a in s,a; s=s.replace(a,b)
import re
assert not re.search('契約[①②]|①②|サービス手数料',s)
open(jp,'w').write(s); print('patch4 ok')
