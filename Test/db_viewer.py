#!/usr/bin/env python3
"""
CollabStudy Database Viewer
A simple script to view and manage the database contents
"""

import sqlite3
import os
from datetime import datetime

def connect_db():
    """Connect to the SQLite database"""
    db_path = 'collabstudy.db'
    if not os.path.exists(db_path):
        print("❌ Database not found. Please run the main application first.")
        return None
    
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        return conn
    except sqlite3.Error as e:
        print(f"❌ Database connection error: {e}")
        return None

def view_users(conn):
    """Display all users in the database"""
    print("\n👥 USERS")
    print("=" * 80)
    
    try:
        cursor = conn.execute("""
            SELECT id, username, email, full_name, study_interests, 
                   is_online, created_at, last_seen
            FROM user
            ORDER BY created_at DESC
        """)
        
        users = cursor.fetchall()
        
        if not users:
            print("No users found in the database.")
            return
        
        for user in users:
            online_status = "🟢 Online" if user['is_online'] else "🔴 Offline"
            created = datetime.fromisoformat(user['created_at']).strftime('%Y-%m-%d %H:%M')
            last_seen = datetime.fromisoformat(user['last_seen']).strftime('%Y-%m-%d %H:%M')
            
            print(f"ID: {user['id']}")
            print(f"Username: {user['username']}")
            print(f"Full Name: {user['full_name']}")
            print(f"Email: {user['email']}")
            print(f"Study Interests: {user['study_interests']}")
            print(f"Status: {online_status}")
            print(f"Created: {created}")
            print(f"Last Seen: {last_seen}")
            print("-" * 80)
    
    except sqlite3.Error as e:
        print(f"❌ Error viewing users: {e}")

def view_study_groups(conn):
    """Display all study groups"""
    print("\n📚 STUDY GROUPS")
    print("=" * 80)
    
    try:
        cursor = conn.execute("""
            SELECT sg.id, sg.name, sg.description, sg.subject, 
                   sg.is_private, sg.max_members, sg.created_at,
                   u.username as creator
            FROM study_group sg
            LEFT JOIN user u ON sg.created_by = u.id
            ORDER BY sg.created_at DESC
        """)
        
        groups = cursor.fetchall()
        
        if not groups:
            print("No study groups found in the database.")
            return
        
        for group in groups:
            privacy = "🔒 Private" if group['is_private'] else "🌐 Public"
            created = datetime.fromisoformat(group['created_at']).strftime('%Y-%m-%d %H:%M')
            
            print(f"ID: {group['id']}")
            print(f"Name: {group['name']}")
            print(f"Subject: {group['subject']}")
            print(f"Description: {group['description']}")
            print(f"Privacy: {privacy}")
            print(f"Max Members: {group['max_members']}")
            print(f"Created by: {group['creator']}")
            print(f"Created: {created}")
            print("-" * 80)
    
    except sqlite3.Error as e:
        print(f"❌ Error viewing study groups: {e}")

def view_group_members(conn):
    """Display group memberships"""
    print("\n👥 GROUP MEMBERSHIPS")
    print("=" * 80)
    
    try:
        cursor = conn.execute("""
            SELECT sgm.id, sg.name as group_name, u.username, u.full_name,
                   sgm.role, sgm.joined_at
            FROM study_group_member sgm
            JOIN study_group sg ON sgm.group_id = sg.id
            JOIN user u ON sgm.user_id = u.id
            ORDER BY sg.name, sgm.role DESC
        """)
        
        memberships = cursor.fetchall()
        
        if not memberships:
            print("No group memberships found in the database.")
            return
        
        current_group = ""
        for membership in memberships:
            if membership['group_name'] != current_group:
                current_group = membership['group_name']
                print(f"\n📚 {current_group}")
                print("-" * 40)
            
            role_icon = "👑" if membership['role'] == 'admin' else "👤"
            joined = datetime.fromisoformat(membership['joined_at']).strftime('%Y-%m-%d %H:%M')
            
            print(f"{role_icon} {membership['username']} ({membership['full_name']}) - {membership['role']}")
            print(f"   Joined: {joined}")
    
    except sqlite3.Error as e:
        print(f"❌ Error viewing group members: {e}")

def view_messages(conn):
    """Display recent messages"""
    print("\n💬 RECENT MESSAGES")
    print("=" * 80)
    
    try:
        cursor = conn.execute("""
            SELECT m.id, m.content, m.message_type, m.created_at,
                   u.username, sg.name as group_name
            FROM message m
            JOIN user u ON m.user_id = u.id
            JOIN study_group sg ON m.group_id = sg.id
            ORDER BY m.created_at DESC
            LIMIT 20
        """)
        
        messages = cursor.fetchall()
        
        if not messages:
            print("No messages found in the database.")
            return
        
        for message in messages:
            created = datetime.fromisoformat(message['created_at']).strftime('%Y-%m-%d %H:%M')
            msg_type = f"[{message['message_type']}]" if message['message_type'] != 'text' else ""
            
            print(f"📝 {message['username']} in {message['group_name']} ({created})")
            print(f"   {msg_type} {message['content']}")
            print("-" * 80)
    
    except sqlite3.Error as e:
        print(f"❌ Error viewing messages: {e}")

def view_database_stats(conn):
    """Display database statistics"""
    print("\n📊 DATABASE STATISTICS")
    print("=" * 80)
    
    try:
        # Count users
        cursor = conn.execute("SELECT COUNT(*) as count FROM user")
        user_count = cursor.fetchone()['count']
        
        # Count online users
        cursor = conn.execute("SELECT COUNT(*) as count FROM user WHERE is_online = 1")
        online_count = cursor.fetchone()['count']
        
        # Count study groups
        cursor = conn.execute("SELECT COUNT(*) as count FROM study_group")
        group_count = cursor.fetchone()['count']
        
        # Count messages
        cursor = conn.execute("SELECT COUNT(*) as count FROM message")
        message_count = cursor.fetchone()['count']
        
        # Count private groups
        cursor = conn.execute("SELECT COUNT(*) as count FROM study_group WHERE is_private = 1")
        private_count = cursor.fetchone()['count']
        
        print(f"👥 Total Users: {user_count}")
        print(f"🟢 Online Users: {online_count}")
        print(f"📚 Total Study Groups: {group_count}")
        print(f"🔒 Private Groups: {private_count}")
        print(f"💬 Total Messages: {message_count}")
        
        # Database file size
        db_size = os.path.getsize('collabstudy.db')
        db_size_mb = db_size / (1024 * 1024)
        print(f"💾 Database Size: {db_size_mb:.2f} MB")
        
    except sqlite3.Error as e:
        print(f"❌ Error viewing statistics: {e}")

def main():
    """Main function to run the database viewer"""
    print("🔍 CollabStudy Database Viewer")
    print("=" * 50)
    
    conn = connect_db()
    if not conn:
        return
    
    try:
        while True:
            print("\n📋 Available Options:")
            print("1. View Users")
            print("2. View Study Groups")
            print("3. View Group Members")
            print("4. View Recent Messages")
            print("5. View Database Statistics")
            print("6. View All Data")
            print("0. Exit")
            
            choice = input("\nEnter your choice (0-6): ").strip()
            
            if choice == '0':
                print("👋 Goodbye!")
                break
            elif choice == '1':
                view_users(conn)
            elif choice == '2':
                view_study_groups(conn)
            elif choice == '3':
                view_group_members(conn)
            elif choice == '4':
                view_messages(conn)
            elif choice == '5':
                view_database_stats(conn)
            elif choice == '6':
                view_users(conn)
                view_study_groups(conn)
                view_group_members(conn)
                view_messages(conn)
                view_database_stats(conn)
            else:
                print("❌ Invalid choice. Please enter a number between 0-6.")
                
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    finally:
        conn.close()

if __name__ == "__main__":
    main()
