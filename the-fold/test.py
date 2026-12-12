import re, pathlib, unittest, subprocess, shutil
root=pathlib.Path(__file__).resolve().parent
class Check(unittest.TestCase):
 def test_links(self):
  for p in root.glob('*.md'):
   for url in re.findall(r'\]\(([^)]+)\)',p.read_text()):
    if not url.startswith('https://'): self.assertTrue((root/url).is_file(),url)
 def test_question(self):
  self.assertTrue((root/'HELD.md').read_text().strip().endswith("Don't tell them what to conclude."))
 @unittest.skipUnless(shutil.which('node'),'Node required')
 def test_round(self):
  js=(root/'index.html').read_text().split('<script>')[1].split('</script>')[0]
  subprocess.run(['node','-e',"""const elements={},document={getElementById(id){return elements[id]??={setAttribute(){}}}};"""+js+"""
for(let t of [0,1]){
 Math.random=()=>t; start();advance();if(step!==0)throw Error('guard');
 for(let i=0;i<3;i++){pick(1);advance()}
 if(target!==t||step!==3||!el('msg').textContent.includes('was '+'AB'[t]+'.'))throw Error('key');
 advance();if(step!==0||history.length)throw Error('reset')
}"""],check=True)
if __name__=='__main__': unittest.main()
