import re,sys,pathlib
m=pathlib.Path(sys.argv[1])/"app/src/main"
def sub(f,a,b,n=1):
    p=m/f; s=p.read_text(); s,c=re.subn(a,b,s,count=n,flags=re.S)
    assert c, f"patch gagal: {f}: {a}"; p.write_text(s)
j="java/com/winlator/cmod/"
sub("AndroidManifest.xml",'android:label="Winlator Ludashi"','android:label="ItchPlay"',0)
# toko itch.io aktif sejak awal
sub(j+"stores/StoreModels.kt",r'"\$id-enabled", false','"$id-enabled", true')
# buka library itch.io jika container sudah siap
sub(j+"MainActivity.java",r'(protected void onCreate\(Bundle savedInstanceState\) \{.*?super\.onCreate\(savedInstanceState\);)',
 r'''\1
        if (savedInstanceState == null && android.content.Intent.ACTION_MAIN.equals(getIntent().getAction())
                && !new com.winlator.cmod.container.ContainerManager(this).getContainers().isEmpty())
            startActivity(new android.content.Intent(this, com.winlator.cmod.stores.StoreActivity.class).putExtra("store", "itch"));''')
# tema dark navy
t=m/(j+"ui/theme/WinZTheme.kt"); s=t.read_text()
a=s.index("private val BlackColors"); b=s.index("private val AmoledColors")
block=s[a:b]
for old,new in {"06070A":"081126","101116":"0E1A36","1C1D23":"172647","303138":"223A6B","24252B":"1B2D54","41434D":"3D5485","2A2B32":"263A63","F4F4F6":"8FB4FF"}.items():
    block=block.replace("0xFF"+old,"0xFF"+new)
t.write_text(s[:a]+block+s[b:])
print("patch OK")
