import smtplib as s
ob =s.SMTP('smtp.gmail.com',587)
ob.ehlo()
ob.starttls()
ob.login('ha847187@gmail.com','Haiderali1234')
subject="test python"
body="i love trading"
massage="subject:{}\n\n".format(subject,body)
listadd=['syedhaidersahil@gmail.com',
         'lbibi@gmail.com']
ob.sendmail('ha847187@gmail.com',listadd,massage)
print('send mail')
ob.quit