from pathlib import Path
import runpy
base=Path(__file__).parent
exec((base/'test_v040.py').read_text().split('with sync_playwright()')[0])
s=s.replace('window.test40={','window.test40={get ready(){return ready42},get m(){return list42},get ed(){return cm},flush42,manager42,openSearch,saveWorkspace,restore42,closeDoc,last42,')
mock=mock.replace('testStorage={}','testStorage={}').replace('window.log40=[];',"""if(window.parent.saved)fs40=window.parent.saved;window.parent.saved=fs40;window.log40=[];""")
Path('mock.html').write_text('<script>'+mock+'</script>'+s)
