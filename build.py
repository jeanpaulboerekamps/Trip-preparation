from pathlib import Path
import base64
root=Path(__file__).parent
src=root/"source"
html=(src/"index.html").read_text()
css=(src/"leaflet.css").read_text()+"\n"+(src/"style.css").read_text()
leaflet=(src/"leaflet.js").read_text()
engine=(src/"jspdf.js").read_text()+"\n;\n"+(src/"engine.js").read_text()
worker=base64.b64encode(engine.encode()).decode()
app=(src/"app.js").read_text()
html=html.replace('<link rel="stylesheet" href="/static/leaflet.css">','<style>\n'+css+'\n</style>').replace('<link rel="stylesheet" href="/static/style.css">','')
html=html.replace('<script defer src="/static/leaflet.js"></script>','').replace('<script defer src="/static/app.js"></script>','')
def safe(text):return text.replace("</script","<\\/script")
scripts='<script>\n'+safe(leaflet)+'\n</script>\n<script type="text/plain" id="worker-code">'+worker+'</script>\n<script>\n'+safe(app)+'\n</script>\n'
html=html.replace("</body>",scripts+"</body>")
licenses="\n".join((src/f).read_text() for f in ["LEAFLET-LICENSE.txt","JSPDF-LICENSE.txt"])
html="<!--\nThird party licenses:\n"+licenses.replace("--","—")+"\n-->\n"+html
(root/"index.html").write_text(html,encoding="utf-8")
