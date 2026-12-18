set -e
cd "$(dirname "$0")"
fuser -k 8002/tcp >/dev/null 2>&1 || true
rm -rf out && cp -r orig out
python3 patch.py out newTt.js agency.css talent.js talent.css >/dev/null
cat admin.css >> out/assets/index-tCak8nVF.css
python3 patch2.py out/assets/index-FoI9Bhlr.js admin.js
rm -f out/images/sato.jpg out/images/sato-sq.jpg
python3 patch3.py out
python3 patch4.py out
cp final_images/*.jpg out/images/
node -e "require(process.env.ACORN||'/tmp/node_modules/acorn').parse(require('fs').readFileSync('out/assets/index-FoI9Bhlr.js','utf8'),{ecmaVersion:2024,sourceType:'module'});console.log('parse ok')"
V=$(date +%s)
sed -i "s#assets/index-FoI9Bhlr.js#assets/index-FoI9Bhlr.js?v=$V#; s#assets/index-tCak8nVF.css#assets/index-tCak8nVF.css?v=$V#" out/index.html
grep -o 'assets/[^"]*' out/index.html
