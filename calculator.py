# GIT Fundamentals:
# one tema lo 20 members unapudu andaru difernt wrk chestuntaru, eevryone has their own document, whever they are writing thy writig in thir owne docum..
# to collabrate this we are suing "*giTHUB*". Github is the place where we collabrate&work. and every employee can see other 20 employee data.
# Ex: today i uploaded some data and next day i uploaded some other data means im updating data, neneu eni times update chesina nen update cheyakamundu una anni files alane untundi
# we can track like this is called "version controlling"
# aythe after 5days tarvata nenu new code raste nak error vachindi apudu neny 4th daya chesina code ki recover cheyochu, these feasibilites are given by git &github.
# git is Techonology.
# Github, gitlab, gitprocess are tools.
# eh ani tools code ni upload and pull, push cheyali anna we use *Git commands*.
# Git: veriosn control -record every change made to the files over the time.
# type of verison controls:
# local:Version maintined in local computers.
# centralized:versin will be mainted in centralized location. but user dont know epudu push chesaru enti ani.
# distrubuted:distrubuted version control mean it is "git", git lo ela version control jarugutundi ante as we discussed we have 20people as they have their own reposirory(folder) 20people have access to all reposi..access will be distrubuted to all.
# 20peo pull&push the code.everyone know what others are doing.
# Git is is opensource version control system- started fom 2005.
# Git commnds to perform operations
# Git commnds execute ki we have github.github lo una folders meda opertins jaragadaniki eh git commnds work avutayi.
# it has differt kind of operations.
# Github is online platform that hosts the repositories(folders)
# First install git on server.

# once git installed set the username and email using below codes.
# (.venv) PS C:\Hanumanpython> git config --global user.name "Hanuman"
# (.venv) PS C:\Hanumanpython> git config --global user.email "mamathagolla8@gmail.com"
# set vscode as default editor e can set if needed
# (.venv) PS C:\Hanumanpython> git config --global core.editor "code --wait"
# To chekc all configuration:
# git config list


# ****Terminologies*****:
# **Repository**: project folder - it has git version history , git user. within repository we have directories.
# **working directory**: current folders or files for editing
# **commit*: saving the selected or current chnges. every commit has commitID.
# **staging area*: comit ayna chnages ni push cheyali.oka code ni save ni save chesaka next github lo push cheyali, staging ante they are ready, step1 comit chesi step2 ki push cheyadaniki ready una code ni staging antam.
# ante comit(save) cheasam kani inak push cheyaledu dani staging antam.
# chnages selected for nexe comit/push.
# **Branch*: every development it may happen like this.example we have project repository.
# Eh repository ni 3 copies(branches) la teskoni 1 is main nundi dev nudi test la divide chesi, main has what repostiry is contain ,in dev whateevr developments doing daily mainting in dev ,test in test once done it will push in main.
# each branch used for diff purpose without effecting main branch.
# main(live) branch has original code. these all are called branches.


# ***Git architecture.**:
# First we have working directory(folder--example incdrive we create folder and start write code correct(this is the first place where we create and modify whatevr we do with files))
# next whetevr code we have we send them to staging area (means we save them) from staging will send to local repostory(one file will create with .git in our ocal machine(commited version history)) from here it will push to remote repostiry guthub.
# these are 4stages we have.
# we need below commnds for these:
# git add  - to track the file
# git commit
# git push
#git status-- incase nenu gid add chesi apesi next day status chuste manm ekada apesamo chupistundi.*you stage the data ani left it ani chupistundi(ante comit ki ready undi ani as we discussed erler*
#Git-Children -force
# Code ni git loki push cheyakamundu we have to check status of the data.
# first git init chyeali the very first time chesinapudu it will show empty bcz first time e are pushing code.
# And it will create **.git** folder when we do git init. in tis case gitstaus cheste naku "Untracked files:" o/p vastundi enduk ante ah file related em github intha varaku nenu store cheyaledu.
# To track the first first we do "git add"
# life cycle of this first we have 
# Untracked files--add to stage -- comit--push.
#git restore --stage calculator.py: it will only restored staged one not commited one

# git add calculator.py  - here i can add multiple file along with "calculator.py" 
# or naku oka 10 files unay 10 statge(add) cheyali ante-- "git add." ila "." pedithe curent directory lo una anni files add aypotayi.
# git add filename ==one file will be stage.
# git add. == all files in a current directory(folder)
# git add -a == stage all files in that entire repository(directory)
# git status
# git commit -m "Added code for all aggregations - hanuma" ==  *-m* stands for "main". ila oka message kuda istunam,in real time,mana ID details istam.
# commit lo we can see all detail id, when , what we did ani.
#git revert HEAD: first commit chesaka rever cheyagalam if i want to revert.


def add(a, b):
    return a + b

def substract(a, b):
    return a - b-2-3


def multiply(a, b):
    return a * b

def multiply(c, d):
    return c * d

def divide(u, r):
    if r == 0:
        raise ValueError("Denominator cannt be zero.")
    return u / r


print("Caluculator Functions:")
print("Addition:2+3=", add(2, 3))
print("substraction:2-3=", substract(2, 3))
print("multiply:2*3=", multiply(2, 3))
print("division:2//3=", divide(2, 3))

