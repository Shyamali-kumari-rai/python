from pymongo import MongoClient
from bson import ObjectId
client = MongoClient("mongodb+srv://youtube:youtube@cluster0.j5rvda1.mongodb.net/ytmanager", tlsAllowInvalidCertificates=True)


db = client["ytmanager"]

video_collection = db["videos"]

print(video_collection)

def add_video(name, time):
    video_collection.insert_one({"name" : name, "time" : time})


def list_videos():
    for video in video_collection.find():
         print(f"ID: {video['_id']}, Name: {video['name']} and Time: {video['time']}")

def update_video(video_id, name, time):
   video_collection.update_one({'_id': ObjectId(video_id)}, {"$set": {"name": new_name, "time": new_time}})

def  delete_video(video_id):
   video_collection.delete_one({"_id": video_id})

def main():
    while True:
        print("\n Youtube manger App")
        print("1. list all videos")
        print("2. add a new videos")
       
        print("3. update a videos")
        print("5. Exit a new videos")
        choice = input("enter your choice:")
        if choice == '1':
            list_videos()
        elif choice == '2':
            name = input("enter the video name: ")
            time = input("enter the video time: ")
            add_video(name, time)
        elif choice == '3':
            video_id = input("enter the video id to update: ")
            name = input("enter the update video name: ")
            time = input("enter the update video time: ")
            update_video(name, time)
        elif choice == '4':
                    video_id = input("enter the video id to update: ")
                    delete_video(video_id, name, time)
        elif choice =='5':
             break
        else:
             print("invalid choice")



if __name__ == "__main__":
    main()