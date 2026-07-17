import requests 
import time
from concurrent.futures import ThreadPoolExecutor
import random
import pygame
import sys




# Generating relevant URLs for the API requests

base_url= 'https://jsonplaceholder.typicode.com'
end_points = ['/posts' , '/comments' , '/albums' , '/photos' , '/todos' , '/users']

def generate_random_url():

    #Picks random list element
    #For /users ID is limited to 10   other endpoints get up to 100 

    end_point = end_points[random.randint(0,len(end_points)-1)]

    if not(end_point == '/users'):

        random_id = str(random.randint(1,100))
        return base_url +end_point + '/' + random_id
        
    else:
        random_id = str(random.randint(1,10))
        return base_url +end_point + '/' + random_id





# Stress Test
### Simulating massive amount of requests hitting the server every second asynchronously -> and logging the details ###


#makes random method requests and times them returns -> response , time taken , request method 
def fetch_url():

    methods = ["GET" , "POST" , "DELETE"]

    #### randomize method
    method = methods[random.randint(0,len(methods)-1)]
    try:
        match method:

            case "GET":
                url = generate_random_url()
                start = time.time()
                response = requests.get(url)
                end = time.time()

                duration  = end - start
                return response , duration , method

            #dropping last endpoint /   to get clean url 
            case "POST":

                body = {
                        'title': 'test',
                        'body': 'top secret message',
                        'userId': 1,
                        }

                raw_url = generate_random_url().split("/")
                raw_url.pop()
                clean_url = "/".join(raw_url) 

                start = time.time()
                response = requests.post(clean_url , data=body)
                end = time.time()

                duration  = end - start
                return response , duration , method

            case "DELETE":
                url = generate_random_url()
                start = time.time()
                response = requests.delete(url)
                end = time.time()

                duration  = end - start
                return response , duration , method

            case _:
                return "Invalid Method"
    except Exception as e:
        print(f"\nUnable to continue : {e}")
        print("\nMoving to next call")
    

# keeps track of all the requests 
process_details = {
                    "GET" : 0 ,
                    "POST" : 0 ,
                    "DELETE" : 0 ,
                    "total_requests" : 0 ,
                    "successful_requests" : 0 ,
                    "failed_requests" : 0 ,
                    "total_time" : 0 
                }

def update_process_details (raw_details , for_stress_test = True):
    # response , duration , method 
    if for_stress_test:
        details = raw_details.result()
    else:
        details = raw_details
    #updating method type
    process_details[details[2]] += 1

    #updating total requests
    process_details["total_requests"] += 1 

    #updating total time
    process_details["total_time"] += details[1]

    #updating status(successful , failed)
    if (int(details[0].status_code) >= 200 and int(details[0].status_code) <=299):
        process_details["successful_requests"] += 1 
    else:
        process_details["failed_requests"] += 1 


# --- # --- # --- # --- #
def log_process_details (process_details):

    print(f"""\nTOTAL REQUESTS MADE :: {process_details["total_requests"]} 
              \nSUCCESSFUL REQUESTS :: {process_details["successful_requests"]} 
              \nFAILED REQUESTS :: {process_details["failed_requests"]} 
              \nAVERAGE TIME PER REQUEST :: {(process_details["total_time"] / process_details["total_requests"]):.3f}seconds
              \nGET REQUEST :: {process_details["GET"]} TIMES
              \nPOST REQUEST :: {process_details["POST"]} TIMES
              \nDELETE REQUEST :: {process_details["DELETE"]} TIMES
              \n""")
# --- # --- # --- # --- #





#Input for type of test 
print("\nInput L : for live monitoring")
print("\nInput S : for stress test")
test_type = input()

if test_type == "L":
    print("\nLive test window opening...\n")
elif test_type == "S":
    print("\nStress test started\n")

    # --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- #
    # --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- #

    # handing out tasks to threads  - pool of 4 

    with ThreadPoolExecutor(max_workers=4) as executor:
        print("\n making API calls please wait ...")
        for i in range(100):
            future = executor.submit(fetch_url)

            # callback
            future.add_done_callback(update_process_details)


    log_process_details(process_details)
    sys.exit()

    # --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- #
    # --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- ## --- # --- # --- # --- #
else :
    print("\nInvalid input ~ Exiting script\n\n")
    sys.exit()







#Live test window - pygame-ce
#initializing
pygame.init()

#window spects
height = 550
width  = 800
screen  = pygame.display.set_mode((width,height))

#FPS
fps = pygame.time.Clock()

#font
text_font = pygame.font.SysFont("Arial" , 15)

def draw_text(text,font,text_col,x,y):
    img = font.render(text,True,text_col)
    screen.blit(img,(x,y))

#window title
pygame.display.set_caption("API - Monitoring")


#calls to draw , x_co_ordinate position

call_to_draw = []
x_co_ordinate = 60

#main window loop(game loop)
running = True 
while running :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False 

    #background colour
    screen.fill((1,37,48))

    #graph -> time/call
    pygame.draw.line(screen, (0, 0, 0), (50,50), (50, 325), 5)
    pygame.draw.line(screen, (0, 0, 0), (50,325), (750, 325), 5)



    #text details   - graph labeling , titles

    draw_text("Average Time (ms) : ",text_font,(110, 122, 255),50,370)
    draw_text("Total Calls       : ",text_font,(110, 122, 255),50,390)
    draw_text("Failed            : ",text_font,(110, 122, 255),50,410)
    draw_text("Success           : ",text_font,(110, 122, 255),50,430)
    draw_text("GET               : ",text_font,(110, 122, 255),50,450)
    draw_text("POST              : ",text_font,(110, 122, 255),50,470)
    draw_text("DELETE            : ",text_font,(110, 122, 255),50,490)

    draw_text("300ms",text_font,(0,255,0),5,275)
    draw_text("600ms",text_font,(60,200,0),5,225)
    draw_text("900ms",text_font,(120,150,0),5,175)
    draw_text("1200ms",text_font,(180,90,0),5,125)
    draw_text("1500ms",text_font,(255,0,0),5,75)






    # API call - single threaded
    response = fetch_url()
    # keeping track of calls 
    update_process_details(response , False)

    #updating details
    draw_text(f"{(process_details["total_time"] / process_details["total_requests"]):.3f}",text_font,(155,155,255),200,370)
    draw_text(f"{process_details["total_requests"]}",text_font,(155,155,255),200,390)
    draw_text(f"{process_details["failed_requests"]}",text_font,(155,155,255),200,410)
    draw_text(f"{process_details["successful_requests"]}",text_font,(155,155,255),200,430)
    draw_text(f"{process_details["GET"]}",text_font,(155,155,255),200,450)
    draw_text(f"{process_details["POST"]}",text_font,(155,155,255),200,470)
    draw_text(f"{process_details["DELETE"]}",text_font,(155,155,255),200,490)

    #calculating where to draw the call history,status , recording it in a list
    time_taken = int(response[1]*1000)
    time_to_pixel = time_taken/6
    y_co_ordinate = 325 - time_to_pixel
    x_current = x_co_ordinate
    status = response[0].status_code
    if status>=200 and status <=299:
        status = (0,255,0) ; 
    else : 
        status = (255,0,0)
    call_details = [y_co_ordinate,status,x_current]
    call_to_draw.append(call_details)


    #clearing screen if too many calls are made - keeping data as it is 
    if len(call_to_draw)>32: call_to_draw.clear() ; x_co_ordinate = 60 ; 


    #deawing calls that have been recorded

    for call in call_to_draw:
            pygame.draw.rect(screen, call[1], (call[2],call[0], 10, 10))
            

    #indicator
    pygame.draw.rect(screen, (0,255,0), (500,400, 10, 10))
    draw_text("SUCCESSFUL",text_font,(0,255,0),525,400)

    pygame.draw.rect(screen, (255,0,0), (500,450, 10, 10))
    draw_text("FAILED",text_font,(255,0,0),525,450)


    x_co_ordinate +=20

    #re-rendering the display
    pygame.display.flip()
    #FPS setting
    fps.tick(30)