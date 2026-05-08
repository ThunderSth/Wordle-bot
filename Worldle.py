from pathlib import Path
file_path = Path(__file__).parent / "5_words.txt"
f = open(file_path, "r")


global words
words = ((f.read()).splitlines())
from tkinter import *
window = Tk()
possibilites_window = Tk()
global frequency
frequency = []

def score(words):
    global frequency
    score_list = []
    for word in range(len(words)):
        scoren = 0
        for bokstav in range(26):
            bokstaven = chr(bokstav+97)
            if words[word].count(bokstaven) != 0:
                for num, letter in frequency:
                    if letter == bokstaven:
                        scoren+=num
        score_list.append([scoren,words[word]])
    return sorted(score_list, key=lambda x: x[0], reverse=True)  

def count_letters_in_list(words):
    letters = []
    occurences = []
    for word in range(len(words)):
        for characther in range(5):
            letters.append(words[word][characther])
    for letterer in range(26):
            letter = chr(letterer+97)
            occurences.append([letters.count(letter),letter])
    return sorted(occurences, key=lambda x: x[0], reverse=True) 


def eliminate_black(ord_att_ta_bort):
    global words
    return [word for word in words if not any(char in word for char in ord_att_ta_bort)]

def eliminate_yellow(gula,gula_bokstäver):
    global words
    words = [word for word in words if all(char in word for char in gula_bokstäver)]
    bad_words=[]
    if gula != "-----":
        for ord in range(len(words)):
            for bokstav in range(5):
                if words[ord][bokstav] == gula[bokstav] and gula[bokstav] !="-":
                    bad_words.append(words[ord])
        for bad_word in bad_words:
            if bad_word in words: 
                words.remove(bad_word) 
    return words

def eliminate_green(guess):
    global words
    print(guess)
    new_words = []
    if guess != "-----":
        for ord in range(len(words)):
            a = False
            for bokstav in range(5):
                if guess[bokstav] !="-" and guess[bokstav] != words[ord][bokstav]:
                    a = True
            if a == False:
                new_words.append(words[ord])
        words = new_words
    return words

def elimninate(ord_att_ta_bort,guess,gula,gula_bokstäver):
    global words
    print(ord_att_ta_bort,guess,gula,gula_bokstäver)
    words = eliminate_black(ord_att_ta_bort)
    words  = eliminate_yellow(gula,gula_bokstäver)
    words = eliminate_green(guess)
    remaning = words
    return words

def elimiate_duplicates(duplicate):
    global words
    for i in words:
        if i.count(duplicate)>1:
            words.remove(i)


def check_duplicates(gula,gröna,guess,fel_bokstäver,gula_bokstäver):
    print(f"Dessa är det: {fel_bokstäver,gröna,gula,gula_bokstäver}")
    global words
    duplicates = []
    for i in range(5):
        if guess.count(guess[i]) > 1: 
            duplicates.append([guess[i],[i]])
    dupes_2 = []
    for i in duplicates:
        if gröna[i[1][0]] !="-":
            dupes_2.append([i[0],"green"])
        elif gula[i[1][0]] !="-":
            dupes_2.append([i[0],"yellow"])
        else:
            dupes_2.append([i[0],"black"])
    dupes_2 = [dupes_2[0][1],dupes_2[1][1]]

    if dupes_2 == ["black","black"]:
        print("2 svarta")
        words = elimninate(fel_bokstäver,gröna,gula,gula_bokstäver)
    
    if dupes_2 == ["green","black"] or dupes_2 == ["black","green"]:
        print("svart och grön")
        fel_bokstäver.remove(duplicates[0][0])
        elimiate_duplicates(duplicates[0][0])
        words = elimninate(fel_bokstäver,gröna,gula,gula_bokstäver)

    if dupes_2 == ["yellow","black"] or dupes_2 == ["black","yellow"]:
        print("svart och gul")
        fel_bokstäver.remove(duplicates[0][0])
        elimiate_duplicates(duplicates[0][0])
        words = elimninate(fel_bokstäver,gröna,gula,gula_bokstäver)

    if dupes_2 == ["green","green"]:
        print("2 gröna")
        words = eliminate_black(fel_bokstäver)
        words  = eliminate_yellow(gula,gula_bokstäver)
        special_words=[]
        for ord in words:
            if ord[duplicates[0][1][0]] == duplicates[0][0] and ord[duplicates[1][1][0]] == duplicates[1][0]:
                special_words.append(ord)
        words = special_words
        print(words)
        for charachter in range(len(gröna)):
            print(gröna[charachter],duplicates[0][0].lower())
            if gröna[charachter] == duplicates[0][0].lower():
                gröna = gröna[:charachter] + "-" + gröna[charachter+1:]
        print(gröna.upper)
        words = eliminate_green(gröna.upper())
    return words
 
#check_duplicates("-----","-alls","HALLS",["H"],[])
#words = elimninate(["E","T","U","I","O","P","S","D","F","G","H","N","M"],"-RA--","-----",[""]) 
frequency = count_letters_in_list(words)
rankings = score(words)[0]

window.geometry("400x400")
window.title("Wordle bot")


start_word = "AROSE"
letter_1 = start_word[0] 
letter_2 = start_word[1]
letter_3 = start_word[2]
letter_4 = start_word[3]
letter_5 = start_word[4]
color_green="#538d4e"
color_black = "#3a3a3c"
color_yellow = "#b59f3b"
color_white = "#f8f8f8"
window.configure(background="#121213")
size = 6
höjd = 3 
s = 20

colors = ["#3a3a3c", "#b59f3b", "#538d4e"]  
button_states = {}

def change_color(button):
    current_index = button_states.get(button, 0)
    new_index = (current_index + 1) % len(colors)
    button.config(bg=colors[new_index], activebackground=colors[new_index])
    button_states[button] = new_index

def calculate():
    global frequency
    global words
    button_1_color = letter_1_button.cget("bg")
    button_2_color = letter_2_button.cget("bg")
    button_3_color = letter_3_button.cget("bg")
    button_4_color = letter_4_button.cget("bg")
    button_5_color = letter_5_button.cget("bg")
    gula = "-----"
    s = gula
    gröna = "-----"
    fel_bokstäver=[]
    output = letter_1_button.cget("text") + letter_2_button.cget("text") + letter_3_button.cget("text") + letter_4_button.cget("text") +letter_5_button.cget("text") 
    if button_1_color == color_black:
        fel_bokstäver.append(letter_1_button.cget("text"))
    if button_1_color == color_yellow:
        gula = gula[:0] + (letter_1_button.cget("text")) + gula[1:]
        letter_1_button.config(background=color_black,activebackground=color_black)
    if button_1_color == color_green:
        gröna = gröna[:0] + (letter_1_button.cget("text")) + gröna[1:]    

    if button_2_color == color_black:
        fel_bokstäver.append(letter_2_button.cget("text"))
    if button_2_color == color_yellow:
        gula = gula[:1] + (letter_2_button.cget("text")) + gula[2:]
        letter_2_button.config(background=color_black,activebackground=color_black)
    if button_2_color == color_green:
        gröna = gröna[:1] + (letter_2_button.cget("text")) + gröna[2:]
    
    if button_3_color == color_black:
        fel_bokstäver.append(letter_3_button.cget("text"))
    if button_3_color == color_yellow:
        gula = gula[:2] + (letter_3_button.cget("text")) + gula[3:]
        letter_3_button.config(background=color_black,activebackground=color_black)
    if button_3_color == color_green:
        gröna = gröna[:2] + (letter_3_button.cget("text")) + gröna[3:]
    
    if button_4_color == color_black:
        fel_bokstäver.append(letter_4_button.cget("text"))
    if button_4_color == color_yellow:
        gula = gula[:3] + (letter_4_button.cget("text")) + gula[4:]
        letter_4_button.config(background=color_black,activebackground=color_black)
    if button_4_color == color_green:
        gröna =gröna[:3] + (letter_4_button.cget("text")) + gröna[4:]
    
    if button_5_color == color_black:
        fel_bokstäver.append(letter_5_button.cget("text"))
    if button_5_color == color_yellow:
        gula = gula[:4] + (letter_5_button.cget("text")) + gula[5:]
        letter_5_button.config(background=color_black,activebackground=color_black)
    if button_5_color == color_green:
        gröna = gröna[:4] + (letter_5_button.cget("text")) + gröna[5:]
    gula_bokstäver = list(gula.replace("-",""))
    gula.lower()
    gröna.lower()
    print(gula_bokstäver,gula,gröna,fel_bokstäver)
    guess = letter_1_button.cget("text")+letter_2_button.cget("text")+letter_3_button.cget("text")+letter_4_button.cget("text")+letter_5_button.cget("text")
    if len((set(guess)))!=len(guess):
        words = check_duplicates(gula,gröna,guess,fel_bokstäver,gula_bokstäver)
    else:
        words = elimninate(fel_bokstäver,gröna,gula,gula_bokstäver)
    frequency = count_letters_in_list(words)
    rankings = score(words)
    update_possibiltes(words)
    print(words)
    if len(list(set(words))) ==0:
        info_skylt1.config(text=f"No possible word")
    else:
        rankings = rankings[0]
        info_skylt1.config(text=f"Number of possibiliets: {len(list(set(words)))}")
        print(f"Bästa ord: {rankings[1]}, antal möjligheter: {len(list(set(words)))}")
        letter_1_button.config(text=rankings[1][0])
        letter_2_button.config(text=rankings[1][1])
        letter_3_button.config(text=rankings[1][2])
        letter_4_button.config(text=rankings[1][3])
        letter_5_button.config(text=rankings[1][4])

possiblites_label = Label(possibilites_window, text="Input results to calculate possibilites")
mellanrum = Label(possibilites_window,text="")
mellanrum2 = Label(possibilites_window,text="")
mellanrum.pack()
possiblites_label.pack()
mellanrum2.pack()


def restart():
    f = open(r"C:\Users\bjorn\Documents\Textfiler\5_words.txt", "r")
    global words
    words = ((f.read()).splitlines())
    letter_1_button.config(text=start_word[0],bg=color_black)
    letter_2_button.config(text=start_word[1],bg=color_black)
    letter_3_button.config(text=start_word[2],bg=color_black)
    letter_4_button.config(text=start_word[3],bg=color_black)
    letter_5_button.config(text=start_word[4],bg=color_black)
    for key in button_states:
        button_states[key] = 0
    info_skylt1.config(text=f"Number of possibiliets: {len(words)}")
    possiblites_label.config(text="Input results to calculate possibilites")
print("\n Nytt spel: \n ---------------------------------------- \n")



info_skylt1 = Label(window,text=f"Number of possibiliets: {len(words)}",font=("Helvetica", 14,"bold"),background="#121213",fg=color_white)


letter_1_button = Button(window,text=letter_1,font=("Helvetica", s,"bold"),background=color_black,activebackground=color_black,fg=color_white,activeforeground=color_white,command=lambda: change_color(letter_1_button))
letter_2_button = Button(window,text=letter_2,font=("Helvetica", s,"bold"),background=color_black,activebackground=color_black,fg=color_white,activeforeground=color_white,command=lambda: change_color(letter_2_button))
letter_3_button = Button(window,text=letter_3,font=("Helvetica", s,"bold"),background=color_black,activebackground=color_black,fg=color_white,activeforeground=color_white,command=lambda: change_color(letter_3_button))
letter_4_button = Button(window,text=letter_4,font=("Helvetica", s,"bold"),background=color_black,activebackground=color_black,fg=color_white,activeforeground=color_white,command=lambda: change_color(letter_4_button))
letter_5_button = Button(window,text=letter_5,font=("Helvetica", s,"bold"),background=color_black,activebackground=color_black,fg=color_white,activeforeground=color_white,command=lambda: change_color(letter_5_button))

calculate_button = Button(window,text="Calculate",font=("Helvetica", s,"bold"),background=color_black,activebackground=color_black,fg=color_white,activeforeground=color_white, command = calculate)
Restart_button = Button(window,text="Restart",font=("Helvetica", s,"bold"),background=color_black,activebackground=color_black,fg=color_white,activeforeground=color_white, command = restart)


buttons = [letter_1_button,letter_2_button,letter_3_button,letter_4_button,letter_5_button]
info_skylt1.place(x=85,y=250)




x_ = 90
difference = 40
letter_1_button.place(x=x_,y=50)
letter_2_button.place(x=x_+difference,y=50)
letter_3_button.place(x=x_+(difference*2),y=50)
letter_4_button.place(x=x_+(difference*3),y=50)
letter_5_button.place(x=x_+(difference*4),y=50)

calculate_button.place(x=120,y=115)
Restart_button.place(x=130,y=180)


possibilites_window.title("Possibilites")


def update_possibiltes(the_words):
    remaining = []
    for word in the_words:
        remaining.append(word)
    for i in range((len(remaining)//15)+1):
        remaining.insert((i+1)*15,"\n")
    remaining = (' '.join(remaining))
    possiblites_label.config(text=remaining)


window.mainloop()

#while True:
  #  for i in range (6):
  #      frequency = count_letters_in_list(words)
   #     rankings = score(words)[0]
     #   print(f"Bästa ord: {rankings[1]}, antal möjligheter: {len(list(set(words)))}")
    #    fel_bokstäver = list(input("Vilka bokstäver är fel? "))
      #  gula = (input("Fyll i de gula bokstäverna: "))
      #  gröna = (input("Fyll i de gröna bokstäverna: "))
       # gula_bokstäver = list(gula.replace("-",""))
       # print(fel_bokstäver,gröna,gula,gula_bokstäver)
       # words = elimninate(fel_bokstäver,gröna,gula,gula_bokstäver)