import json
P=json.load(open('posts.json'))
times=[f"{9+i//2:02d}:{'00' if i%2==0 else '30'}" for i in range(30)]
NAME="art510335 🧸💗 kuMa"
BIO="🧸💗クレヨンのくま kuMa と、カラフルでかわいいグッズのお店🌈 Crayon bear kuMa & colorful kawaii goods from Tokyo ✨ #kawaii"
SITE="https://suzuri.jp/tomoz0927"
print(len(NAME),len(BIO))
prof=f"""x.comのプロフィールを次のとおりに変えて。文字は一字も変えないで。終わったらプロフィール画面を開いて、反映されたか報告して。

・名前：{NAME}
・自己紹介：{BIO}
・ウェブサイト：{SITE}
・ユーザー名（@の後ろ）：art510335 に変えて。使えない場合は変えずに「使えなかった」と報告して。
・アイコンとヘッダー画像は変えないで（画像は大谷さんが自分で選ぶ）。
"""
dele="""【取り消せない操作です。内容を確かめてから貼ってください】
x.comの @soysaucedavid（変更後は @art510335）で、醤油の投稿をすべて消して。
1. 予約投稿の一覧を開いて、予約されている投稿をすべて削除して。
2. プロフィールの投稿一覧を開いて、これまでに投稿したポストをすべて削除して。リポストやいいねは触らないで。
3. 終わったら、予約一覧とプロフィールの投稿一覧が空になったかを確認して、消した件数を報告して。
途中で確認画面が出たら、削除を選んで進めて。ほかのアカウントの投稿には触らないで。
"""
lines=["x.comで次の30本を予約投稿に登録して。本文は改行も含めて一字も変えないで。","本文の中のURLはそのまま入れて（リンクカードで商品の写真が出ます）。画像ファイルの添付はしなくていい。","終わったら予約一覧を確認して、30本の日時と言語を一覧にして報告して。",""]
for p,t in zip(P,times):
    lines.append(f"【{p['n']}】2026年12月20日 {t}（{p['lang']}）\n{p['text']}\n")
sched="\n".join(lines)
open('paste_1_delete.txt','w').write(dele)
open('paste_2_profile.txt','w').write(prof)
open('paste_3_schedule_1220.txt','w').write(sched)
md=["# SUZURI宣伝 くまの kuMa（ピンクのTシャツ、30言語）","","商品：art335 kuMa パジャマ.com（スタンダードTシャツ、トロピカルピンク）","URL："+P[0]['text'].split('\n')[1],"","| # | 時刻 | 言語 | Xの文字数 |","|---|---|---|---|"]
for p,t in zip(P,times): md.append(f"| {p['n']} | 12/20 {t} | {p['lang']} | {p['weight']}/280 |")
md.append("")
for p in P: md+= [f"## {p['n']} {p['lang']}","```",p['text'],"```",""]
open('posts.md','w').write("\n".join(md))
json.dump({"times":times,"name":NAME,"bio":BIO,"site":SITE},open('meta.json','w'),ensure_ascii=False)
