from tkinter import *
import random
import threading

Verbes = [
	#Infinitive,Past Simple,Past Participle,Traduction
	["be","was were","been","être"],
	["beat","beat","beaten","battre"],
	["become","became","become","devenir"],
	["begin","began","begun","commencer"],
	["bite","bit","bitten","mordre"],

	["blow","blew","blown","souffler (se moucher)"],
	["break","broke","broken","casser"],
	["bring","brought","brought","apporter"],
	["build","built","built","construire"],
	["buy","bought","bought","acheter"],

	["catch","caught","caught","attraper"],
	["choose","chose","chosen","choisir"],
	["come","came","come","venir"],
	["cost","cost","cost","coûter"],
	["cut","cut","cut","couper"],

	["do","did","done","faire"],
	["draw","drew","drawn","dessiner"],
	["drink","drank","drunk","boire"],
	["drive","drove","driven","conduire"],
	["eat","ate","eaten","manger"],

	["fall","fell","fallen","tomber"],
	["feel","felt","felt","ressentir"],
	["fight","fought","fought","se battre"],
	["find","found","found","trouver"],
	["fly","flew","flown","voler (dans les airs)"],

	["forget","forgot","forgotten","oublier"],
	["get","got","got","obtenir"],
	["give","gave","given","donner"],
	["go","went","gone","aller"],
	["grow","grew","grown","grandir,pousser"],

	["hang","hung","hung","pendre,suspendre"],
	["have","had","had","avoir"],
	["hear","heard","heard","entendre"],
	["hide","hid","hidden","cacher"],
	["hit","hit","hit","frapper"],

	["hold","held","held","tenir"],
	["hurt","hurt","hurt","blesser,mal"],
	["keep","kept","kept","garder(continuer)"],
	["know","knew","known","savoir,connaître"],
	["leave","left","left","quitter,laisser"],

	["lend","lent","lent","prêter"],
	["let","let","let","permettre,laisser(~tomber)"],
	["lie","lay","lain","s'allonger"],
	["light","lit","lit","allumer,éclairer"],
	["lose","lost","lost","perdre"],

	["make","made","made","faire,fabriquer"],
	["mean","meant","meant","signifier"],
	["meet","met","met","rencontrer"],
	["pay","paid","paid","payer"],
	["put","put","put","mettre"],

	["read","read","read","lire"],
	["ride","rode","ridden","aller à bicyclette/cheval"],
	["ring","rang","rung","sonner,téléphoner"],
	["rise","rose","risen","monter,s'élever"],
	["run","ran","run","courir"],

	["say","said","said","dire"],
	["see","saw","seen","voir"],
	["sell","sold","sold","vendre"],
	["send","sent","sent","envoyer"],
	["shine","shone","shone","briller"],

	["shoot","shot","shot","tirer,marquer"],
	["show","showed","shown","montrer"],
	["shut","shut","shut","fermer"],
	["sing","sang","sung","chanter"],
	["sit","sat","sat","s'asseoir"],

	["sleep","slept","slept","dormir"],
	["speak","spoke","spoken","parler"],
	["spend","spent","spent","dépenser,passer"],
	["stand","stood","stood","se tenir debout"],
	["steal","stole","stolen","voler,dérober"],

	["swim","swam","swum","nager"],
	["take","took","taken","prendre"],
	["teach","taught","taught","enseigner"],
	["tear","tore","torn","déchirer"],
	["tell","told","told","dire,raconter"],

	["think","thought","thought","penser"],
	["throw","threw","thrown","jeter,lancer"],
	["understand","understood","understood","comprendre"],
	["wake","woke","woken","réveiller"],
	["wear","wore","worn","porter(vêtements)"],

	["win","won","won","gagner"],
	["write","wrote","written","écrire"]
]

#---------------初始---------------

root = Tk()
root.title("English Verbs Training")
root.geometry("550x525")
root.resizable(0,0)
#root.iconbitmap("icon.ico")

#分数变量
NumTraining : int = 0#练习的次数
Score : int = 0#分数

EntryBox = []#装Entry
LigneVerbe = []#设置每行的词
BtnState : int = 1 #按钮的当前状态，1=待检查，2=检查完等查看答案，3=下一个
AllCorrect : bool

#选词区间
Intervalle = [0,len(Verbes) - 1]

#---------------窗口---------------

#函数
def ButtonSet():
	global BtnState
	if BtnState == 1:#待检查
		Validation()
		if AllCorrect == False:
			btn.config(text="Correction")
			BtnState = 2
		else:
			btn.config(text="NEXT")
			BtnState = 3
			Correction()
	elif BtnState == 2:#检查完等查看答案
		Correction()
		btn.config(text="NEXT")
		BtnState = 3
	elif BtnState == 3:#下一个
		btn.config(text="Valider")
		BtnState = 1
		scoreL.config(text="Average Score: " + str(round(Score/NumTraining/3,2)) + "/5")
		creatTraining()

def creatTraining():
	global NumTraining
	if len(EntryBox):
		for i in range(20):
			EntryBox[i].destroy()
	EntryBox.clear()
	LigneVerbe.clear()
	NumTraining = NumTraining + 1
	#配置
	for i in range(20):#4*5
		EntryBox.append(Entry(root,width=12,font=("Times New Roman",13)))
	for i in range(5):
		num = random.randint(Intervalle[0], Intervalle[1])
		while num in LigneVerbe:
			num = random.randint(Intervalle[0], Intervalle[1])
		LigneVerbe.append(num)
	#放置
	for l in range(int(len(EntryBox)/4)):
		for i in range(4):
			EntryBox[(l*4)+i].place(x=i * 128 + 25,y=l*55+170)
			if i == 3:
				EntryBox[(l*4)+3].insert(0,Verbes[LigneVerbe[l]][i])
				EntryBox[(l*4)+3].config(state="disabled")

def Validation():
	global Score
	global AllCorrect
	AllCorrect = True
	for l in range(int(len(EntryBox)/4)):
		for i in range(4):
			if EntryBox[(l*4)+i].cget("state") != "disabled":
				if EntryBox[(l*4)+i].get().lower().strip() == Verbes[LigneVerbe[l]][i]:
					Score = Score + 1
					EntryBox[(l*4)+i].config(fg="green")
				else:
					EntryBox[(l*4)+i].config(fg="red")
					AllCorrect = False
			else:
				continue

def Correction():
	for l in range(int(len(EntryBox)/4)):
		for i in range(4):
			if EntryBox[(l*4)+i].cget("state") != "disabled":
				if  EntryBox[(l*4)+i].get().lower().strip() != Verbes[LigneVerbe[l]][i]:
					EntryBox[(l*4)+i].delete(0,END)
					EntryBox[(l*4)+i].insert(0,Verbes[LigneVerbe[l]][i])
			else:
				continue

#---------------控制台---------------

#控制台输入选择区间
def setIntervalle():
	while True:
		print("Intervalle:",Intervalle[0] + 1,";",Intervalle[1] + 1)
		UserInput = input("Saisir l'Intervalle des Verbes. *';' pour Découper les 2 Nombres. *Saisir 'showVerbs' pour afficher la liste des verbes.\n")
		if UserInput != "showVerbs":
			Select = UserInput.strip().split(";")
			if len(Select) == 2:
				if CanConvertToINT(Select[0]) and CanConvertToINT(Select[1]):
					for i in range(2):
						if int(Select[i]) < 1:
							Select[i] = 1
						elif int(Select[i]) > len(Verbes):
							Select[i] = len(Verbes)

					if abs(int(Select[0]) - int(Select[1])) + 1 >= 5:
						Intervalle[0] = int(Select[0]) - 1
						Intervalle[1] = int(Select[1]) - 1
						print("\n")
					else:
						print(">ERREUR! Intervalle est moins de 5 !\n\n")
				else:
					print(">ERREUR! Ecrivez des nombres entier !\n\n")
			else:
				print(">ERREUR! Vous devez saisir 2 valeur !\n\n")
		else:
			showVerbs()

#判断数字能否转换为int类型
def CanConvertToINT(value):
	try:
		int(value)
		return True
	except ValueError:
		return False

#显示词库
def showVerbs():
	print("\n")
	print(f"{"Num":<7} {"Infinitif":<14} {"Prétérit":<14} {"P-Passé":<14} {"Traduction"}")
	for n in range(len(Verbes)):
		print(f"{n + 1:<7} {Verbes[n][0]:<14} {Verbes[n][1]:<14} {Verbes[n][2]:<14} {Verbes[n][3]}")
	print("\n")

#---------------配置---------------

#标题
BigTl = Label(root,text="English Verbs Training",font=("Arial Black",28))
BigTl.pack()
#分数显示
scoreL = Label(root,text="Average Score: nan/5",font=("Arial",18))
scoreL.pack()
#按钮
btn = Button(root,text="Valider",font=("Arial Black",18),background="#F0F0F0",width=14,command=ButtonSet)
btn.place(anchor=CENTER,x=275,y=475)
#显示动词类型
VType = [
	Label(root,text="Infinitif",font=("Arial",16)),
	Label(root,text="Prétérit",font=("Arial",16)),
	Label(root,text="P-Passé",font=("Arial",16)),
	Label(root,text="Traduction",font=("Arial",16))
]
for v in range(4):
	VType[v].place(anchor=CENTER,x=v * 128 + 80,y=135)

threading.Thread(target=setIntervalle, daemon=True).start()

creatTraining()
root.mainloop()

