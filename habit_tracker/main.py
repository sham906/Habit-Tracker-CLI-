import json
JSON_FILE='habits.json'
def load_habits():
    try:
        with open(JSON_FILE,'r') as file:
            return json.load(file)
    except:
        return []
def save_habits(habits):
    with open(JSON_FILE,'w') as file:
        json.dumps(habits,file,indent=4)
def add_habits(habits):
    title=input('enter your title:')
    habit={
        'id':len(habits)+1,
        'title':title,
        'completed':False
    }
    habits.append(habit)
    save_habits(habits)
def show_habits(habits):
    if not habits:
        print('not found any habits')
    for habit in habits:
        status='ok' if habit['completed'] else 'none'
        print(f"{habit['id']} - {habit['title']} - {status}")
def complete_habits(habits):
    habit_id=int(input('enter id of habit to compelte:'))
    for habit in habits:
        if habit['id']==habit_id:
            habit['completed'] = True
            save_habits(habits)
            print(f"✅ Habit '{habit['title']}' marked as completed!")
            return
    print('❌ No habit found with that ID.')
def delete_habits(habits):
    habit_id=int(input('enter id of habit to delete:'))
    for habit in habits:
        if habit['id']==habit_id:
            habits.remove(habit)
            save_habits(habits)
            print(f"✅ Habit '{habit['title']} marked as deleted!")
            return
    print('❌ No habit found with that ID.')
def main():
    habits=load_habits()
    while True:
        print('1. Add habit')
        print('2. View habits')
        print('3. complete habits')
        print('4. Delete habits')
        print('5. Quit')
        choice=int(input('Choose an option:'))
        if choice==1:
            add_habits(habits)
        elif choice==2:
            show_habits(habits)
        elif choice==3:
            complete_habits(habits)
        elif choice==4:
            delete_habits(habits)
        elif choice==5:
            print('goodbye')
            break
        else:
            print('invalid option')
if __name__ == '__main__':
    main()
