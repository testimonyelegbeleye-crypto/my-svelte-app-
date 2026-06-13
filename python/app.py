from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app, resources={r"/api/*" : {"origins" : "http://localhost:5173"}})

def init_db():
  conn_db = sqlite3.connect("users_chats.db")
  cursor = conn_db.cursor()

  cursor.execute("""
  CREATE TABLE IF NOT EXISTS messages (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  friend_name TEXT,
  sender_msg TEXT,
  sent_by TEXT
  )
  """)
  
  conn_db.commit()
  conn_db.close()
  



def send_message_to_frontend(userId):
  conn_db = sqlite3.connect("users_chats.db")
  conn_db.row_factory = sqlite3.Row
  cursor = conn_db.cursor()

  cursor.execute("SELECT * FROM messages WHERE user_id=?", (userId,))
  rows = cursor.fetchall()

  message_list = []
  current_users = []

  if rows:
    message_list.append({
      "friendName" : rows[0]["friend_name"],
      "friendMessages" : []
    })
    current_users.append(rows[0]["friend_name"])

  for row in rows:
    if row["friend_name"] not in current_users:
      message_list.append({
        "friendName" : row["friend_name"],
        "friendMessages" : []
      })
      current_users.append(row["friend_name"])
    if row["friend_name"] in current_users:
      for i in range(len(message_list)):
        if row["friend_name"] == message_list[i]["friendName"]:
          message_list[i]["friendMessages"].append({
            "message" : row["sender_msg"],
            "sentBy" : row["sent_by"]
          })
          
        
           
      
            
  conn_db.close()

  return message_list

@app.route("/api/messages/<int:userId>")
def get_messages(userId):
  return jsonify(send_message_to_frontend(userId))



def add_new_contact_to_backend(friend_name, user_id):
  conn_db = sqlite3.connect("users_chats.db")
  cursor = conn_db.cursor()

  cursor.execute("INSERT INTO messages(friend_name, user_id) VALUES(?,?)", (friend_name, user_id,))

  conn_db.commit()
  conn_db.close()
  
  
@app.route("/api/messages/add/new/contact", methods=['POST'])
def saveContact():
  data = request.json
  friend_name = data.get("contactName")
  user_id = data.get("userId")

  if friend_name and user_id is not None:
    add_new_contact_to_backend(friend_name, user_id)
    return ({"contact" : "successfully save"}), 201
  return ({"contact" : "could not save to backend"}), 400




def add_messages_to_backend(user_id, sender_msg, sent_by, friend_name):
  conn_db = sqlite3.connect("users_chats.db")
  cursor = conn_db.cursor()

  cursor.execute("INSERT INTO messages(user_id, sender_msg, sent_by, friend_name) VALUES(?,?,?,?)", (user_id, sender_msg, sent_by, friend_name,))

  conn_db.commit()
  conn_db.close()

@app.route("/api/messages/send/message", methods=['POST'])
def add_messages():
  data = request.json
  user_id = data.get("userId")
  sender_msg = data.get("senderMsg")
  sent_by = data.get("sentBy")
  friend_name = data.get("friendName")
  
  if user_id is not None and sender_msg and sent_by and friend_name is not None:
    add_messages_to_backend(user_id, sender_msg, sent_by, friend_name)
    return ({"message" : "save successfully"}), 201
  return ({"message" : "could not save"}), 400
  

  




if __name__ == '__main__':
  init_db()
  app.run(debug=True)
  
