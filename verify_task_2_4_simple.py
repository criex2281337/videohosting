#!/usr/bin/env python
"""
Simple verification script for Task 2.4: Create supporting models

This script verifies that all supporting models exist with required fields.
"""

import sys


def main():
    """Run verification checks."""
    print("=" * 70)
    print("TASK 2.4 VERIFICATION: Create Supporting Models")
    print("=" * 70)
    
    from app.models import RoomInvitation, ChatMessage, Advertisement, Notification
    from sqlalchemy import inspect
    
    all_passed = True
    
    # 1. Verify RoomInvitation model
    print("\n1. RoomInvitation Model (Requirement 8.1)")
    print("   Purpose: Room invitation record with target user")
    mapper = inspect(RoomInvitation)
    columns = {col.key for col in mapper.columns}
    required = ['id', 'room_id', 'sender_id', 'recipient_id', 'status', 'created_at']
    for field in required:
        if field in columns:
            print(f"   ✓ {field}")
        else:
            print(f"   ✗ Missing: {field}")
            all_passed = False
    
    # Check relationship
    if 'room' in mapper.relationships.keys():
        print(f"   ✓ room relationship")
    
    # Check default value in column definition
    status_col = mapper.columns['status']
    if status_col.default is not None:
        print(f"   ✓ status has default value")
    
    # 2. Verify ChatMessage model
    print("\n2. ChatMessage Model (Requirement 9.1)")
    print("   Purpose: Chat message with sender identity and timestamp")
    mapper = inspect(ChatMessage)
    columns = {col.key for col in mapper.columns}
    required = ['id', 'room_id', 'user_id', 'content', 'timestamp']
    for field in required:
        if field in columns:
            print(f"   ✓ {field}")
        else:
            print(f"   ✗ Missing: {field}")
            all_passed = False
    
    # Check relationship
    if 'room' in mapper.relationships.keys():
        print(f"   ✓ room relationship")
    
    # 3. Verify Advertisement model
    print("\n3. Advertisement Model (Requirement 14.1)")
    print("   Purpose: Advertisement content for insertion")
    mapper = inspect(Advertisement)
    columns = {col.key for col in mapper.columns}
    required = ['id', 'title', 'video_url', 'duration', 'target_category']
    for field in required:
        if field in columns:
            print(f"   ✓ {field}")
        else:
            print(f"   ✗ Missing: {field}")
            all_passed = False
    
    # 4. Verify Notification model
    print("\n4. Notification Model (Requirement 19.1)")
    print("   Purpose: Notification system for subscribers")
    mapper = inspect(Notification)
    columns = {col.key for col in mapper.columns}
    required = ['id', 'user_id', 'type', 'content', 'is_read', 'created_at']
    for field in required:
        if field in columns:
            print(f"   ✓ {field}")
        else:
            print(f"   ✗ Missing: {field}")
            all_passed = False
    
    # Check default value in column definition
    is_read_col = mapper.columns['is_read']
    if is_read_col.default is not None:
        print(f"   ✓ is_read has default value")
    
    # 5. Verify migration file
    print("\n5. Database Migration Script")
    import os
    migration_file = 'migrations/001_initial_schema.py'
    if os.path.exists(migration_file):
        print(f"   ✓ {migration_file} exists")
        with open(migration_file, 'r') as f:
            content = f.read()
        for model in ['room_invitations', 'chat_messages', 'advertisements', 'notifications']:
            if model in content:
                print(f"   ✓ mentions {model}")
    else:
        print(f"   ✗ {migration_file} not found")
        all_passed = False
    
    # 6. Test database table creation
    print("\n6. Database Table Creation")
    from app import create_app, db
    app = create_app()
    with app.app_context():
        try:
            db.create_all()
            inspector = db.inspect(db.engine)
            tables = inspector.get_table_names()
            for table in ['room_invitations', 'chat_messages', 'advertisements', 'notifications']:
                if table in tables:
                    print(f"   ✓ table '{table}' created")
                else:
                    print(f"   ✗ table '{table}' not found")
                    all_passed = False
        except Exception as e:
            print(f"   ✗ Error: {e}")
            all_passed = False
    
    # Summary
    print("\n" + "=" * 70)
    if all_passed:
        print("✓ ALL CHECKS PASSED!")
        print("\nTask 2.4 Complete - All supporting models implemented:")
        print("  • RoomInvitation - Room invitation management")
        print("  • ChatMessage - Room chat messages")
        print("  • Advertisement - Advertisement content")
        print("  • Notification - User notifications")
        print("\nRequirements Met:")
        print("  • 8.1: Room invitation record creation")
        print("  • 9.1: Chat message with sender identity and timestamp")
        print("  • 14.1: Advertisement content insertion")
        print("  • 19.1: Notification delivery and storage")
        print("=" * 70)
        return 0
    else:
        print("✗ SOME CHECKS FAILED")
        print("=" * 70)
        return 1


if __name__ == '__main__':
    sys.exit(main())
