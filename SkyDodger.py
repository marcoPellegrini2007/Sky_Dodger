import pygame
import pygame.tests
pygame.init()
i_crediti=[
    "Crediti del Gioco",
    "Il gioco 'Sky Dodger' è stato creato da:",
    "- Marco Pellegrini:Full-Stack Developer",
    "Il gioco è stato sviluppato utilizzando il linguaggio di programmazione ",
    "Python e la libreria Pygame.",
    "Non è stata utilizzata intelligenza artificiale per la creazione di questo ",
    "gioco.",
    "La realizzazione del gioco è frutto di un intenso studio di 3 mesi su",
    " Python e la libreria Pygame.            "
    "Grazie per aver giocato!"
]
#bisogna aggiungere delle schermate bianche per i punteggi vari in modo che si vedono bene e anche delle schermate bianche per gli fps
#sistemare per bene il conto alla rovescia della schermata delle istruzioni
#aggiungere dei suoni come fase conclusiva del lavoro
record_punteggio = 0 
aereo_y=0
istruzione_eseguita = False
suono_ambiente=pygame.mixer.music.load("suoni/suono_ambiente.wav")
suono_punti=pygame.mixer.music.load("suoni/suono_punti.wav")
suono_gameover=pygame.mixer.music.load("suoni/game_over.wav")
istruzioni = pygame.image.load("immagini/istruzioni.png")
istruzioni=pygame.transform.scale(istruzioni,(960,540))
suono_immagine=pygame.image.load("immagini/suono.png")
suono_immagine=pygame.transform.scale(suono_immagine,(80,80))
schermo = pygame.display.set_mode((960,540))
nuvole = pygame.image.load("immagini/nuvola.png").convert_alpha()
gameover=pygame.image.load("immagini/gameover.png").convert_alpha()
gameover=pygame.transform.scale(gameover,(700,200))
aereo = pygame.image.load("immagini/aereo.png").convert_alpha()
aereo = pygame.transform.scale(aereo,(200,200))
palazzo = pygame.image.load("immagini/palazzo.png").convert_alpha()
sfondo_gioco=pygame.image.load("immagini/sfondo_gioco.jpg").convert_alpha()
sfondo_gioco = pygame.transform.scale(sfondo_gioco,(schermo.get_size()))
palazzo=pygame.transform.scale(palazzo,(300,600))
luce = False
accensione = True
colore1 = "white"
colore2 = "white"
colore3 = "white" 
conferma1=None
conferma2=None
conferma3=None
#queste sono le variabili inziali
sfondo_iniziale = pygame.image.load("immagini/cielo_iniziale.jpg").convert()
sfondo_iniziale = pygame.transform.scale(sfondo_iniziale,(schermo.get_size()))
quadrato_fps=pygame.surface.Surface((100,30))
quadrato_fps_rect=pygame.rect.Rect(0,0,200,50)
quadrato_fps.fill("white")
quadrato_punteggio_gioco=pygame.surface.Surface((300,40))
quadrato_punreggio_gioco_rect=pygame.rect.Rect(650,20,500,100)
quadrato_punteggio_gioco.fill("white")
def suono_ambiente_oggetto():
    pygame.mixer.music.stop()
    pygame.mixer.music.load("suoni/suono_ambiente.wav")
    pygame.mixer.music.play()
def suono_punti_oggetto():
    pygame.mixer.music.stop()
    pygame.mixer.music.load("suoni/suono_punti.wav")
    pygame.mixer.music.play()
def game_over_oggetto():
    pygame.mixer.music.stop()
    pygame.mixer.music.load("suoni/game_over.wav")
    pygame.mixer.music.play()
def suono_crediti_oggetto():
    pygame.mixer.music.stop()
    pygame.mixer.music.load("suoni/suono_crediti.wav")
    pygame.mixer.music.play()

def sfondo_iniziale_oggetto(): 
    global altezza_schermo,lunghezza_schermo                                       #creare uno sfondo iniziale per averlo in memoria
    altezza_schermo=schermo.get_height()
    lunghezza_schermo = schermo.get_width()
    altezza_sfondo = sfondo_iniziale.get_height()
    lunghezza_sfondo = sfondo_iniziale.get_width()
    for y in range(0,altezza_schermo,altezza_sfondo):
        for x in range(0,lunghezza_schermo,lunghezza_sfondo):
            schermo.blit(sfondo_iniziale,(x,y))
    suono()
def suono():
    rect_immagine=suono_immagine.get_rect()
    rect_immagine.center= 900,80
    schermo.blit(suono_immagine,rect_immagine)
def resetta_variabili_di_stato():
    global done3, done4, done5, done6, aereo_y, velocita, posizione_palazzo,conteggio,posizione_nuvola_cont,nuvola_rect,tempo_iniziale,record_punteggio,istruzione_eseguita
    done3 = False
    done4 = False
    done5 = False
    done6 = False
    conteggio=0
    aereo_y = 0
    velocita = 0
    posizione_palazzo = 900
    posizione_nuvola_cont=-500
    tempo_iniziale=0
def tasti_iniziali():#questi sono i tasti iniziali che appariranno per giocare,per visualizzare i crediti o per uscire
    global tasto_1,tasto_2,tasto_3,tasto_1_forma,tasto_2_forma,tasto_3_forma
    tasto_1 = pygame.surface.Surface((400,100))          #tasto 1
    tasto_1_forma=tasto_1.get_rect()
    tasto_1_forma.center = (480,100)
    tasto_1.fill(colore1)
    schermo.blit(tasto_1,tasto_1_forma)
    tasto_2 = pygame.surface.Surface((400,100))        #tasto 2 
    tasto_2_forma=tasto_2.get_rect()
    tasto_2_forma.center = (480,250)
    tasto_2.fill(colore2)
    schermo.blit(tasto_2,tasto_2_forma)
    tasto_3 = pygame.surface.Surface((400,100))         #tasto 3 
    tasto_3_forma=tasto_2.get_rect()
    tasto_3_forma.center = (480,400)
    tasto_3.fill(colore3)
    schermo.blit(tasto_3,tasto_3_forma)
    font1 = pygame.font.SysFont("Times New Roman",70)
    testo1 = font1.render("gioca",True,"black")#qui sto creando il testo per il pulsante 1 per giocare
    rect_testo1=testo1.get_rect()
    rect_testo1.center = tasto_1_forma.center
    schermo.blit(testo1,rect_testo1)
    font2 = pygame.font.SysFont("Times New Roman",70)#qui sto creando il testo per il pulsante 2 per i crediti
    testo2 = font2.render("Crediti",True,"black")
    rect_tasto2=testo2.get_rect()
    rect_tasto2.center=tasto_2_forma.center
    schermo.blit(testo2,rect_tasto2)
    font3 = pygame.font.SysFont("Times New Roman",70)
    testo3 = font3.render("esci",True,"black")
    rect_tasto3=testo3.get_rect()
    rect_tasto3.center = tasto_3_forma.center
    schermo.blit(testo3,rect_tasto3)
def fps(orologio):                                    #qui sono stati creati gli fps che corrispondono ai frame per secondo(frame per second)
    global testo_fps, rect_fps,quadrato_fps,quadrato_fps_rect
    fps_1 = str(int(orologio.get_fps()))  
    font_fps = pygame.font.SysFont("Times New Roman", 30)
    testo_fps = font_fps.render(f"FPS: {fps_1}", True, "black")
    rect_fps = testo_fps.get_rect()
    rect_fps.topleft = (0, 0)
    schermo.blit(testo_fps, rect_fps)
    orologio.tick(100)

def tasti_premuti():                                                    #questi sono i tasti premuti,ricordardarsi di fare i colori nel modo giusto 
    global colore1,luce,accensione,colore2,colore3,done,conferma1,conferma2,conferma3
    for evento in eventi:
        if evento.type == pygame.MOUSEMOTION:
            posizione = evento.pos
            if tasto_1_forma.collidepoint(posizione):
                colore1 = "grey"
                conferma1=True
            elif tasto_2_forma.collidepoint(posizione):
                colore2="grey"
                conferma2=True
            elif tasto_3_forma.collidepoint(posizione):
                colore3="grey"
                conferma3=True

            else:
                colore1="white"
                colore2="white"
                colore3="white"
def tasti_selezionati():                                  #ricordarsi di fare delle prove e ecc dei tasti e far anche sint,mettere i pass per il momento
    global done,tempo_iniziale
    for evento in eventi:
        if evento.type == pygame.MOUSEBUTTONDOWN:
            posizione2 = evento.pos
            if tasto_1_forma.collidepoint(posizione2):
                gioco_inizializzazione()
                gioco()
                tempo_iniziale=0
            elif tasto_2_forma.collidepoint(posizione2):
                visualizzare_crediti()
            elif tasto_3_forma.collidepoint(posizione2):
                print("è stato premuto il tasto 3")
                done= True
def schermata_bianca_crediti():                             #inizio schermata bianca per poi mettere del testo
    global schermata_bianca,rect_schermata_bianca
    schermata_bianca=pygame.surface.Surface((600,300))
    rect_schermata_bianca=schermata_bianca.get_rect()
    schermata_bianca.fill("white")
    rect_schermata_bianca.center=(480,270)
def visualizzare_crediti():                            #la visualizzazione dei crediti deve avvenire all'interno della schermata_bianca_crediti
    global colore_quadratino,orologio
    orologio=pygame.time.Clock()
    suono_crediti_oggetto()
    schermata_bianca_crediti()
    font_frase=pygame.font.SysFont("Times New Roman",20)
    spostamento_y=30
    done2 = False
    while  not done2:
        eventi = pygame.event.get()
        for evento in eventi:
            if evento.type == pygame.QUIT:
                suono_ambiente_oggetto()
                pygame.quit()
                done = True
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                return
        colore_quadratino=(240,240,240)                                            
        schermo.fill((0,0,0))
        sfondo_iniziale_oggetto()
        schermo.blit(schermata_bianca,rect_schermata_bianca)
        y_iniziale=rect_schermata_bianca.top + 10
        font_x=pygame.font.SysFont("Time New Roman",40)
        testo_x=font_x.render("X",True,"black")
        rect_testo_x=pygame.rect.Rect(750,120,testo_x.get_width(),testo_x.get_height())
        quadratino = pygame.surface.Surface((40,27))
        rect_quadratino = quadratino.get_rect()
        rect_quadratino.center = rect_testo_x.center
        quadratino.fill(colore_quadratino)
        global attivazione
        attivazione=False
        #bisogna fare riga per riga perchè ho provato a mettere tutto su una riga ma viene sovrapposto

        for frase in i_crediti:                                           
            testo = font_frase.render(frase,True,"black")
            rect_testo=testo.get_rect()
            rect_testo.topleft = (rect_schermata_bianca.left + 10, y_iniziale)
            schermo.blit(testo,rect_testo)
            y_iniziale+=spostamento_y
            fps(orologio)                     #ricordarsi di settare gli fps a zero
            schermo.blit(quadrato_fps,quadrato_fps_rect)
            schermo.blit(testo_fps,rect_fps)
            schermo.blit(quadratino,rect_quadratino)
            schermo.blit(testo_x,rect_testo_x)
        for evento in eventi:
            if evento.type == pygame.MOUSEBUTTONDOWN:
                posizione2 = evento.pos
                print(posizione2)
                print(rect_testo_x)
                if rect_quadratino.collidepoint(posizione2):
                    suono_ambiente_oggetto()
                    done2=True                    
                    print("sto dentro il quadratino")
        for evento in eventi:
            if evento.type == pygame.MOUSEMOTION:
                posizione3 = evento.pos
                if rect_quadratino.collidepoint(posizione3):
                    colore_quadratino=((100,100,100))
                    quadratino.fill(colore_quadratino)
                    schermo.blit(quadratino,rect_quadratino)
                    schermo.blit(testo_x,rect_testo_x)
                    attivazione = True
                elif not rect_quadratino.collidepoint(posizione3) and not attivazione:
                    colore_quadratino = ("white")
                    quadratino.fill(colore_quadratino)
                    schermo.blit(quadratino,rect_quadratino)
                    schermo.blit(testo_x,rect_testo_x)
                    attivazione = False                                                       #ci sono alcuni errori del quadratino da risolvere,non metto breakpoint ma lo sottolineo

        pygame.display.flip()
def gioco_inizializzazione():
    global done3,y1,x1,velocita,rect_nuvola
    velocita = 0
    done3=False
    altezza_sfondo_gioco=sfondo_gioco.get_height()
    lunghezza_sfondo_gioco=sfondo_gioco.get_width()
    for y1 in range(0,altezza_schermo,altezza_sfondo_gioco):
        for x1 in range(0,lunghezza_sfondo_gioco,lunghezza_schermo):
            schermo.blit(sfondo_gioco,(x1,y1))
    quadrato_fps=pygame.surface.Surface((100,30))
    quadrato_fps_rect=pygame.rect.Rect(0,0,200,50)
    quadrato_fps.fill("white")
    schermo.blit(quadrato_fps,quadrato_fps_rect)
    schermo.blit(testo_fps, rect_fps)
    schermo.blit(quadrato_punteggio_gioco,quadrato_punreggio_gioco_rect)
def conteggio_oggetto(conteggio_x,conteggio_y,colore_conteggio="black",grandezza=50):      #lampeggia bisogna capire il motivo,secondo me è perchè l'immagine viene aggiornata in altri oggetti e quindi si sovrappone lo sfondo con il gioco,da risolvere😞,brk inserito
    global conteggio,rect_testo,font_conteggio,testo_conteggio,quadrato_punteggio_rect,quadrato_punteggio
    font_conteggio=pygame.font.SysFont("Time New Roman",grandezza)
    conteggio=str(conteggio)
    testo_conteggio = font_conteggio.render(f"punteggio={conteggio}",True,colore_conteggio)
    rect_testo=testo_conteggio.get_rect()
    rect_testo.x=conteggio_x#700
    rect_testo.y=conteggio_y#20
    conteggio=int(conteggio)
    conteggio=str(conteggio)
    schermo.blit(testo_conteggio,rect_testo)
    quadrato_punteggio=pygame.surface.Surface((520,80))
    quadrato_punteggio_rect=pygame.rect.Rect((250,50),(600,100))
    print(rect_testo.topleft)
    quadrato_punteggio.fill("white")
    pygame.display.flip()
    conteggio=int(conteggio)
def posizione_nuvola():   #posizionare la nuvola quando il palazzo arriva al centro del suo percorso e poi creare un'altra nuvola quando la nuvola precedente sparisce a sinistra                                          
    global posizione_nuvola_cont,spostamento_nuvola,rect_nuvola,nuvola_rect
    rect_nuvola=pygame.rect.Rect(posizione_nuvola_cont,-200,nuvole.get_width(),200)
    schermo.blit(nuvole,rect_nuvola)
    print(f"posizione palazzo={rect_palazzo.x}")
    nuvola_rect=rect_nuvola.copy
    rect_nuvola.x =posizione_nuvola_cont
    posizione_nuvola_cont -= 8
    if rect_palazzo.x == 268:
        print("creazione nuvola in corso")
        posizione_nuvola_cont = 900
    if rect_nuvola.collidepoint(rect_aereo.x,rect_aereo.y):
        print("stall")
        gravita(10)
    schermo.blit(quadrato_fps,quadrato_fps_rect)
    schermo.blit(testo_fps, rect_fps)
    schermo.blit(quadrato_punteggio_gioco,quadrato_punreggio_gioco_rect)
def posizione_aereo():                                 #aereo sempre in posizione uguale in X cambiare solo la y e immettere anche degli ostacoli mobili e fissi come pavimento e limite del cielo
    global done3,aereo_y,rect_aereo,done4,gioca_ancora,istruzione_eseguita
    gioca_ancora=True
    global rect_schermata_bianca
    rect_aereo.center = 210,aereo_y
    done4 = False
    istruzione_eseguita=True
    eventi = pygame.event.get()
    for evento in eventi:
        if evento.type == pygame.QUIT:
            done3=True
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                aereo_y-=110
                schermo.blit(aereo,rect_aereo)
                # pygame.display.flip()
                print("è stata premuta la barra spaziatrice")
    if rect_aereo.y>400:
        hai_perso()
    if rect_aereo.y<-250:
        hai_perso()
def record():                          
    global record_punteggio,quadrato_punteggio,quadrato_punteggio_rect
    if record_punteggio < conteggio:         #sembra non funzionare questa parte,quindi devo risolvere
        record_punteggio=conteggio
    font_conteggio_record=pygame.font.SysFont("Arial",50,bold=True)
    record_punteggio=str(record_punteggio)
    testo_conteggio_record = font_conteggio_record.render(f"Miglior Punteggio   =   {record_punteggio}",True,"black")      # al posto di record punteggio avevo messo punteggio normale e che quindi non funzionava
    record_punteggio=int(record_punteggio)
    rect_record=testo_conteggio_record.get_rect()
    rect_record.x=200
    rect_record.y=400
    quadrato_record = pygame.surface.Surface((testo_conteggio_record.get_width(),testo_conteggio_record.get_height()))
    quadrato_record.fill("white")
    quadrato_punteggio=pygame.surface.Surface((650,80))
    quadrato_punteggio_rect=pygame.rect.Rect((rect_testo.topleft),(650,100))
    quadrato_punteggio.fill("white")
    schermo.blit(quadrato_record,rect_record)
    schermo.blit(testo_conteggio_record,rect_record)
    pygame.display.flip()
def hai_perso():                                               #richiamare il perso quando si ha perso e far durare questa azione minimo 3 secondi
        global done5,done4,orologio,gioca_ancora,done,done6
        done6=False
        orologio = pygame.time.Clock()#si blocca qui dentro e si deve capire il motivo,fallo domani
        done5 = False
        game_over_oggetto()
        while not done4:
            sfondo_iniziale_oggetto()
            fps(orologio)
            rect_gameover=gameover.get_rect()
            rect_gameover.center=480,270
            schermo.blit(gameover,rect_gameover)
            rect_punteggio_x=250
            rect_punteggio_y=50
            colore_conteggio="Black"
            grandezza = 100
            schermo.blit(quadrato_punteggio,quadrato_punteggio_rect)
            conteggio_oggetto(rect_punteggio_x,rect_punteggio_y,colore_conteggio,grandezza)
            record() 
            pygame.display.flip()
            pygame.time.wait(3000)
            done4=True
        while not done5:
            print("sono dentro il done5")
            parte_iniziale()



def gravita(variabile=3):
        global velocita,aereo_y               #gravita da modificare per alcuni sbalzi che succedono
        velocita += variabile
        aereo_y+= velocita
    
        schermo.blit(aereo,rect_aereo)
        # pygame.display.flip()
def conto_alla_rovescia():#creare un conto alla rovescia per permettere di far controllare il tempo all'utente
    global numero_conto_alla_rovescia,testo_conto_alla_rovescia,rect_testo_conto_alla_rovescia
    done7 = False
    numero_conto_alla_rovescia=5
    while  not done7:
        print(numero_conto_alla_rovescia)
        # print(conto)
        numero_conto_alla_rovescia -= 1
        if numero_conto_alla_rovescia == 0:
            done7 = True
        pygame.time.wait(1000)
        font_conto_alla_rovescia=pygame.font.SysFont("Arial",60)
        testo_conto_alla_rovescia=font_conto_alla_rovescia.render(f"il gioco inizia tra : {numero_conto_alla_rovescia}",True,"Black")
        rect_testo_conto_alla_rovescia=testo_conto_alla_rovescia.get_rect()
        rect_testo_conto_alla_rovescia.center=(500,500)
        schermo.blit(istruzioni,(0,0))
        schermo.blit(testo_conto_alla_rovescia,rect_testo_conto_alla_rovescia)
        pygame.display.flip()

            
def gioco():#azione che inizia quando si clicca gioca,questa è l'azione principale del programma,sviluppare per domani una parte man mano andando avanti
    global done3,rect_aereo,aereo_y,velocita,posizione_nuvola_cont,spostamento_nuvola
    schermo.blit(sfondo_gioco,(x1,y1))
    numero_conto_alla_rovescia=5
    font_conto_alla_rovescia=pygame.font.SysFont("Arial",60)
    testo_conto_alla_rovescia=font_conto_alla_rovescia.render(f"il gioco inizia tra : {numero_conto_alla_rovescia}",True,"Black")
    rect_testo_conto_alla_rovescia=testo_conto_alla_rovescia.get_rect()
    rect_testo_conto_alla_rovescia.center=(500,500)
    rect_aereo=aereo.get_rect()
    orologio = pygame.time.Clock()
    if not istruzione_eseguita:
        schermo.blit(istruzioni,(0,0))
        schermo.blit(testo_conto_alla_rovescia,rect_testo_conto_alla_rovescia) 
        pygame.display.flip()
        conto_alla_rovescia()
    while not done3:
        gioco_inizializzazione()
        gravita()
        posizione_aereo()
        posizioni_palazzo()
        contatto_palazzo()
        posizione_nuvola()
        conteggio_oggetto(650,20)
        schermo.blit(quadrato_fps,quadrato_fps_rect)
        fps(orologio)
        pygame.display.flip()
posizione_palazzo=900
posizione_nuvola_cont=900
spostamento_palazzo = 20
spostamento_nuvola = 20
def posizioni_palazzo():
    global posizione_palazzo,spostamento_palazzo,rect_palazzo,conteggio
    rect_palazzo=palazzo.get_rect()
    rect_palazzo.x=posizione_palazzo
    schermo.blit(palazzo,rect_palazzo)
    posizione_palazzo -= 8
    if posizione_palazzo<-300:
        posizione_palazzo=900
        conteggio+=100
        suono_punti_oggetto()
        
    # pygame.display.flip()
def contatto_palazzo():
    rect_area_palazzo=rect_palazzo.copy() 
    print(rect_aereo.x)
    print(rect_area_palazzo.x)
    if rect_area_palazzo.x  > 107  and rect_area_palazzo.x < 113:
        if rect_aereo.y in range(0,600):
            # print("ce lho fatta ")
            hai_perso()
    


def parte_iniziale():
    global eventi,evento,done,done4,done5,done3,done6
    resetta_variabili_di_stato()
    Fps = pygame.time.Clock()
    done = False
    suono_ambiente_oggetto()
    while not done:
        eventi = pygame.event.get()
        for evento in eventi:
            if evento.type == pygame.QUIT:
                done= True
        orologio = pygame.time.Clock()
        sfondo_iniziale_oggetto()
        tasti_iniziali()
        tasti_premuti()
        tasti_selezionati()
        schermo.blit(quadrato_fps,quadrato_fps_rect)
        fps(orologio)
        pygame.display.flip()       #successivamente da qui devo creare per prima cosa la pagina per uscire premendo quit e come seconda cosa i crediti,per il gioco ci penserò appena finito tutto quanto,penso di fare queste cose in def cosi ho un po piu di ordinatezza
    pygame.quit()
parte_iniziale()      #done6=False