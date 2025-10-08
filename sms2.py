from requests import get
def start_menu():
 
 while True:
 
   sms_input=int(input("*** Welcome to sms sender *** \n 1.Send sms \n 2.check balance \n 3.exit app \n provide option:"))
   return sms_input
  
def sms_option(sms_input):
 if sms_input==1:
    send_sms()
    
 elif sms_input==2:
     check_msg()
 
 elif sms_input==3:
      exit
      
 else:
     print('invalid respond,try again')
 sms_option(start_menu())  
    
    
def send_sms():   
    content=input("enter sms content:")
    receipient=input('enter receipient:')
    sms_id=input('enter sender id:')
    res=msg_sms(receipient,content,sms_id)
    print(res)
    
def msg_sms(to,msg,sender):
    res=get(f'http://sms.smsnotifygh.com/smsapi?key=fe8f0972-42af-448f-89d3-6d22fc5de307&to={to}&msg={msg}&sender_id={sender}')
    return res.text

def balance():
  print('balance high')  
  res2=check_msg()

def check_msg():
    result=get("http://sms.smsnotifygh.com/api/smsapibalance?key=fe8f0972-42af-448f-89d3-6d22fc5de307")
    balance=result.text
    print(balance)
 
sms=start_menu()
sms_option(sms)
