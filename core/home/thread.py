import threading
from .models import *
from faker import Faker
fake = Faker()

import time
import random

class CreateStudentThread(threading.Thread):
    
    def __init__(self , total):
        self.total = total
        threading.Thread.__init__(self)
    
    def run(self):
        try:

            print("Thread execution started")
            channel_layer=get_channel_layer()
            current_total=0
            for i in range(self.total):
                current_total+=1
                student_obj=Students.objects.create(
                    student_name=fake.name(),
                    student_email=fake.email(),
                    address=fake.address(),
                    age=random.randint(18, 30)
                )
                channel_layer = get_channel_layer()
        
        # Just send one test notification to see if it works
                data = {'student_name': student_obj.student_name, 'age': student_obj.age, 'address': student_obj.address, 'current_total': current_total}

                async_to_sync(channel_layer.group_send)(
                   'new_consumer_group', {
                    'type': 'send_notification',
                   'value': json.dumps(data)
                }
              )
            time.sleep(1)
                
        except Exception as e:
            print(e)


        
        
        








        except Exception as e:
            print(e)
            
            
# class AnotherThread(threading.Thread):
    
#     def __init__(self , total):
#         self.total = total
#         threading.Thread.__init__(self)
    
#     def run(self):
#         try:
#             for i in range(self.total):
#                 print(f'We are inside second thread {i}')
#                 time.sleep(1)

#         except Exception as e:
#             print(e)
        