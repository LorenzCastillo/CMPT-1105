def countdown(timer):
    # If I'm counting down from a super simple number, just do it
    if timer == 0:
        print("Blast Off!")
    else:
        print(timer)
        countdown(timer-1)

def main():
    timer = 60
    countdown(timer)

if __name__ == "__main__":
    main()