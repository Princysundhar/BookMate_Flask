from flask import Flask,render_template,request,redirect,session
from DBConnection import Db
import time
app = Flask(__name__)

app.secret_key="1234"

static_path=r"D:\My work\Flask Project\BookMate\BookMate\static\\"

@app.route('/')
def hello_world():
    return render_template("index.html")

@app.route('/login_post',methods=['post'])
def login_post():
    username=request.form['textfield']
    password=request.form['textfield2']
    db=Db()
    data = db.selectOne("select * from login where Username='"+username+"' and Password='"+password+"'")

    if data is None:
        # return "invalid user"
        return "<script>alert('Invalid User')</script>"
    else:
        session['lid']=data['Login_id']

        if data['type'] == 'admin':
            return redirect('/adminhome')
        else:
            return redirect('/userhome')


@app.route('/adminhome')
def adminhome():
    return render_template("admin/index.html")

@app.route('/userhome')
def userhome():
    return render_template("user/index.html")

@app.route('/register')
def register():
    return render_template("user/Register.html")

@app.route('/register_post',methods=['post'])
def register_post():
    username=request.form['textfield']
    gender=request.form['RadioGroup1']
    House_name=request.form['textfield2']
    place=request.form['textfield3']
    post=request.form['textfield4']
    pin=request.form['textfield5']
    Email=request.form['textfield6']
    phone_no=request.form['textfield7']
    password=request.form['textfield8']
    db = Db()
    query1="insert into login(username,password,type) values ('"+Email+"','"+password+"','user')"
    q=db.insert(query1)

    query2 = "insert into user(User_id,User_name,Gender,House_name,place,post,pin,Email,Phone_no) values ('"+str(q)+"','" + username + "','" + gender + "','" + House_name + "','" + place + "','" + post + "','" + pin + "','" + Email + "','" + phone_no + "')"
    q1=db.insert(query2)

    return "<script>alert('Registered successfully');window.location='/'</script>"

@app.route('/view_user')
def view_user():
    db=Db()
    data=db.select("select * from user")
    return render_template("admin/view_registered_user.html",user_data=data)

@app.route('/user_delete/<i>')
def user_delete(i):
    data=Db()
    data.delete("delete from user where User_id='"+i+"'")
    data.delete("delete from login where Login_id='"+i+"'")
    return "<script>alert('Removed');window.location='/view_user'</script>"

@app.route('/category')
def Category():
    return render_template("admin/category_add.html")


@app.route('/category_post',methods=['post'])
def Category_add():
    category_name=request.form['textfield']
    db=Db()
    query="insert into category(category_name) values ('"+category_name+"')"
    db.insert(query)
    return "<script>alert('category added');window.location='/category_view'</script>"


@app.route('/category_edit/<i>')
def Category_update(i):
    db=Db()
    data = db.selectOne("select * from category where category_id='"+i+"'")
    return render_template("admin/category_edit.html",category_data=data)

@app.route('/category_edit_post/<i>',methods=['post'])
def Category_post(i):
    category_name=request.form['textfield']
    db=Db()
    query="update category set category_name='"+category_name+"' where category_id='"+i+"'"
    query=db.update(query)
    return redirect('/category_view')



@app.route('/category_view')
def Category_view():
    db = Db()
    data = db.select("select * from category")

    return render_template("admin/category_view.html", category_data=data)

@app.route('/category_delete/<i>')
def category_delete(i):
    data=Db()
    data.delete("delete from category where category_id='"+i+"'")
    return "<script>alert('Removed');window.location='/category_view'</script>"

@app.route('/view_complaint')
def Compliant():
    db = Db()
    data = db.select("select * from complaint,user where complaint.User_id=user.User_id")
    return render_template("admin/view_complaint.html",complaint_data=data)

@app.route('/send_reply/<i>')
def Reply(i):
    db=Db()
    return render_template("admin/send_reply.html",data=i)

@app.route('/send_reply_post/<i>',methods=['post'])
def Reply_post(i):
    reply=request.form['textarea']
    db=Db()
    query ="update complaint set reply='"+reply+"',reply_date=curdate() where complaint_id='"+i+"'"
    query = db.update(query)
    return redirect('/view_complaint')



@app.route('/view_feedback')
def Feedback():
    db=Db()
    data=db.select("select * from feedback,user where feedback.User_id=user.User_id")
    return render_template("admin/view_feedback.html",feedback_data=data)

@app.route('/view_profile')
def view_profile():
    db=Db()
    data = db.selectOne("select * from user where User_id='"+str(session['lid'])+"'")
    return render_template("user/view_profile.html", profile_data=data)





@app.route('/book_add')
def Book_add():
    db=Db()
    data=db.select("select * from category")
    return render_template("user/Book_add.html",book_data=data)

@app.route('/book_post',methods=['post'])
def Book_post():
    category_id=request.form['select']
    Book_name=request.form['textfield2']
    Author_name=request.form['textfield3']
    Published_date=request.form['textfield4']
    original_price=request.form['textfield5']
    price=request.form['textfield6']
    photo= request.files['fileField']
    dt = time.strftime("%Y%m%d_%H%M%S")
    photo.save(static_path + "image\\" + dt + ".jpg")
    path = "/static/image/" + dt + ".jpg"

    db=Db()
    query = "insert into book(User_id, category_id,Book_name,Author_name,Published_date,original_price,price,photo, status) values ('"+str(session['lid'])+"','"+category_id+"','"+Book_name +"','"+Author_name+"','"+Published_date+"','"+original_price+"','"+price+"','"+path+"','available')"
    db.insert(query)
    return "<script>alert('Book Added');window.location='/book_view'</script>"

@app.route('/book_view')
def Book_view():
    db = Db()
    data=db.select("select * from book,category where book.category_id=category.category_id and User_id='"+str(session['lid'])+"'")

    return render_template("user/Book_view.html", book_data=data)


@app.route('/book_edit/<i>')
def Book_edit(i):
    db=Db()
    data=db.selectOne("select * from book where Book_id='"+i+"'")
    data1=db.select("select * from category")
    return render_template("user/Book_edit.html",book_data=data,data1=data1)

@app.route('/book_edit_post/<i>',methods=['post'])
def book_edit_post(i):
    category_id = request.form['select']
    Book_name = request.form['textfield2']
    Author_name = request.form['textfield3']
    Published_date = request.form['textfield4']
    original_price = request.form['textfield5']
    price = request.form['textfield6']

    db=Db()
    if request.files is not None:
        photo = request.files['fileField']
        if photo.filename != "":
            dt = time.strftime("%Y%m%d_%H%M%S")
            photo.save(static_path + "image\\" + dt + ".jpg")
            path = "/static/image/" + dt + ".jpg"
            db.update("update book set photo='" + path + "' where Book_id='"+i+"'")

    query=db.update("update book set category_id='"+category_id+"',Book_name='"+Book_name+"',Author_name='"+Author_name+"',Published_date='"+Published_date+"',original_price='"+original_price+"',price='"+price+"' where Book_id='"+i+"'")
    return redirect('/book_view')



@app.route('/book_delete/<i>')
def book_delete(i):
    data=Db()
    data.delete("delete from book where Book_id='"+i+"'")
    return "<script>alert('Book Removed');window.location='/book_view'</script>"


@app.route('/view_book_other')
def view_book_other():
    db=Db()
    data=db.select("select * from book,category,user where book.category_id=category.category_id and book.User_id=user.User_id and user.User_id !='"+str(session['lid'])+"'")
    return render_template("user/view_book.html",data=data)


@app.route('/send_request/<i>')
def send_request(i):
    db=Db()
    data=db.insert("insert into request(Book_id,User_id,date,status) VALUES ('"+i+"','"+str(session['lid'])+"',curdate(),'pending')")

    return "<script>alert('Request send');window.location='/view_book_other'</script>"

@app.route('/request_status')
def request_status():
    db=Db()
    data=db.select("select * from book,category,request,user where book.category_id=category.category_id and book.Book_id=request.Book_id and book.User_id=user.User_id and request.User_id='"+str(session['lid'])+"'")
    return render_template("user/view_request_status.html",data=data)


@app.route('/view_request')
def view_request():
    db=Db()
    data=db.select("select * from book,user,request,category where request.User_id=user.User_id and book.category_id=category.category_id and book.Book_id=request.Book_id and book.User_id='"+str(session['lid'])+"'")
    return render_template("user/view_request_approval.html", data=data)


@app.route('/request_approve/<i>')
def request_approve(i):
    db=Db()
    db.update("update request set status='approved' where request_id='"+i+"'")
    return redirect('/view_request')

@app.route('/request_reject/<i>')
def request_reject(i):
    db=Db()
    db.update("update request set status='Rejected' where request_id='"+i+"'")
    return redirect('/view_request')



@app.route('/send_feedback')
def send_feedback():

    return render_template("user/send_feedback.html")

@app.route('/post_feedback',methods=['post'])
def post_feedback():
    feedback_name=request.form['textarea']
    db = Db()
    db.insert("insert into feedback(User_id,feedback_name,date) values('"+str(session['lid'])+"','"+feedback_name+"',curdate())")

    return "<script>alert('feedback send');window.location='/send_feedback'</script>"


@app.route('/send_complaint')
def send_compliant():
    return render_template("user/send_complaint.html")

@app.route('/post_complaint',methods=['post'])
def post_compliant():
    complaint=request.form['textarea']
    db=Db()
    db.insert("insert into complaint(User_id,complaint,date) values('"+str(session['lid'])+"','"+complaint+"',curdate())")
    return "<script>alert('complaint send');window.location='/send_complaint'</script>"

@app.route('/view_reply')
def view_reply():
    db=Db()
    data=db.select("select * from complaint where User_id='"+str(session['lid'])+"'")
    return render_template("user/view_reply.html",data=data)



if __name__ == '__main__':
    app.run()
