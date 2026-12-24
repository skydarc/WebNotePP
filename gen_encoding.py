import json, codecs, pathlib
families={'Arabe':['cp1256','iso8859_6','cp720'],'Langues baltes':['cp1257','iso8859_4','iso8859_13','cp775'],'Langues celtiques':['iso8859_14'],'Cyrillique':['cp1251','iso8859_5','koi8_r','koi8_u','cp866'],'Europe centrale':['cp1250','iso8859_2','cp852'],'Chinois':['gbk','big5'],'Europe orientale':['iso8859_16'],'Grec':['cp1253','iso8859_7','cp737'],'Hébreu':['cp1255','iso8859_8','cp862'],'Japonais':['cp932','euc_jp'],'Coréen':['cp949'],'Europe du nord':['iso8859_10','cp865'],'Thaï':['cp874','tis_620'],'Turc':['cp1254','iso8859_9','cp857'],'Europe occidentale':['cp1252','iso8859_1','iso8859_15','cp437','cp850','cp858','mac_roman'],'Vietnamien':['cp1258']}
def label(c):
 if c=='cp932':return 'Shift-JIS (CP932)'
 if c=='cp949':return 'CP949 (EUC-KR étendu)'
 if c.startswith('cp125') or c=='cp874':return 'Windows-'+c[2:]
 if c.startswith('cp'):return 'OEM '+c[2:]
 return c.upper().replace('ISO8859_','ISO-8859-').replace('_','-')
tables={}; groups={}
for fam,cs in families.items():
 groups[fam]=[]
 for c in cs:
  name=label(c);groups[fam].append(name);d={}
  def add(b):
   try:
    s=b.decode(c,'strict')
    if len(s)==1:d[b.hex()]=s
   except UnicodeError:pass
  for x in range(256):add(bytes([x]))
  if c in ['gbk','big5','cp932','euc_jp','cp949']:
   for x in range(128,256):
    if bytes([x]).hex() in d:continue
    for y in range(256):add(bytes([x,y]))
   if c=='euc_jp':
    for x in range(0xa1,0xff):
     for y in range(0xa1,0xff):add(bytes([0x8f,x,y]))
  tables[name]=d
pathlib.Path('web/encodings-0401.js').write_text('window.WNCodePages='+json.dumps(tables,ensure_ascii=True,separators=(',',':'))+';window.WNCodeGroups='+json.dumps(groups,ensure_ascii=True,separators=(',',':'))+';\n')
