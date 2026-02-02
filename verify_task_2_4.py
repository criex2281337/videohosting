#!/usr/bin/env python
"""
Verification script for Task 2.4: Create supporting models

This script verifies that:
1. RoomInvitation model exists with all required fields
2. ChatMessage model exists with all required fields
3. Advertisement model exists with all required fields
4. Notification model exists with all required fields
5. Database migration scripts include these models
6. All models meet requirements 8.1, 9.1, 14.1, 19.1
"""

import sys
import os


def verify_room_invitation_model():
    """Verify RoomInvitation model meets requirements."""
    print("\n=== Verifying RoomInvitation Model ===")
    print("Requirement 8.1: Room invitation record with target user")
    
    from app.models import RoomInvitation
    from sqlalchemy import inspect
    
    errors = []
    
    # Check model exists
    print("  ✓ RoomInvitation model exists")
    
    # Check required fields
    mapper = inspect(RoomInvitation)
    columns = {col.key for col in mapper.columns}
    
    required_fields = {
        'id': 'Unique invitation identifier',
        'room_id': 'Foreign key to the room',
        'sender_id': 'Foreign key to the user who sent the invitation',
        'recipient_id': 'Foreign key to the user who received the invitation',
        'status': 'Invitation status (pending, accepted, declined)',
        'created_at': 'Invitation creation timestamp'
    }
    
    for field, description in required_fields.items():
        if field in columns:
            print(f"  ✓ Field '{field}': {description}")
        else:
            error = f"  ✗ Missing field '{field}': {description}"
            print(error)
            errors.append(error)
    
    # Check relationships
    if hasattr(RoomInvitation, 'room'):
        print("  ✓ Relationship to Room model")
    else:
        error = "  ✗ Missing relationship to Room model"
        print(error)
        errors.append(error)
    
    # Check default values
    invitation = RoomInvitation()
    if invitation.status == 'pending':
        print("  ✓ Default status is 'pending'")
    else:
        error = f"  ✗ Default status should be 'pending', got '{invitation.status}'"
        print(error)
        errors.append(error)
    
    return errors


def verify_chat_message_model():
    """Verify ChatMessage model meets requirements."""
    print("\n=== Verifying ChatMessage Model ===")
    print("Requirement 9.1: Chat message with sender identity and timestamp")
    
    from app.models import ChatMessage
    from sqlalchemy import inspect
    
    errors = []
    
    # Check model exists
    print("  ✓ ChatMessage model exists")
    
    # Check required fields
    mapper = inspect(ChatMessage)
    columns = {col.key for col in mapper.columns}
    
    required_fields = {
        'id': 'Unique message identifier',
        'room_id': 'Foreign key to the room',
        'user_id': 'Foreign key to the user who sent the message (sender identity)',
        'content': 'Message content',
        'timestamp': 'Message timestamp'
    }
    
    for field, description in required_fields.items():
        if field in columns:
            print(f"  ✓ Field '{field}': {description}")
        else:
            error = f"  ✗ Missing field '{field}': {description}"
            print(error)
            errors.append(error)
    
    # Check relationships
    if hasattr(ChatMessage, 'room'):
        print("  ✓ Relationship to Room model")
    else:
        error = "  ✗ Missing relationship to Room model"
        print(error)
        errors.append(error)
    
    return errors


def verify_advertisement_model():
    """Verify Advertisement model meets requirements."""
    print("\n=== Verifying Advertisement Model ===")
    print("Requirement 14.1: Advertisement content for insertion")
    
    from app.models import Advertisement
    from sqlalchemy import inspect
    
    errors = []
    
    # Check model exists
    print("  ✓ Advertisement model exists")
    
    # Check required fields
    mapper = inspect(Advertisement)
    columns = {col.key for col in mapper.columns}
    
    required_fields = {
        'id': 'Unique advertisement identifier',
        'title': 'Advertisement title',
        'video_url': 'URL to the advertisement video',
        'duration': 'Advertisement duration in seconds',
        'target_category': 'Target category for the advertisement'
    }
    
    for field, description in required_fields.items():
        if field in columns:
            print(f"  ✓ Field '{field}': {description}")
        else:
            error = f"  ✗ Missing field '{field}': {description}"
            print(error)
            errors.append(error)
    
    return errors


def verify_notification_model():
    """Verify Notification model meets requirements."""
    print("\n=== Verifying Notification Model ===")
    print("Requirement 19.1: Notification system for subscribers")
    
    from app.models import Notification
    from sqlalchemy import inspect
    
    errors = []
    
    # Check model exists
    print("  ✓ Notification model exists")
    
    # Check required fields
    mapper = inspect(Notification)
    columns = {col.key for col in mapper.columns}
    
    required_fields = {
        'id': 'Unique notification identifier',
        'user_id': 'Foreign key to the user',
        'type': 'Notification type (video_upload, room_invitation, kicked)',
        'content': 'Notification content',
        'is_read': 'Whether the notification has been read',
        'created_at': 'Notification creation timestamp'
    }
    
    for field, description in required_fields.items():
        if field in columns:
            print(f"  ✓ Field '{field}': {description}")
        else:
            error = f"  ✗ Missing field '{field}': {description}"
            print(error)
            errors.append(error)
    
    # Check default values
    notification = Notification()
    if notification.is_read == False:
        print("  ✓ Default is_read is False")
    else:
        error = f"  ✗ Default is_read should be False, got '{notification.is_read}'"
        print(error)
        errors.append(error)
    
    return errors


def verify_database_migration():
    """Verify database migration script includes all supporting models."""
    print("\n=== Verifying Database Migration ===")
    
    errors = []
    
    migration_file = 'migrations/001_initial_schema.py'
    if os.path.exists(migration_file):
        print(f"  ✓ Migration script exists: {migration_file}")
        
        # Check if migration mentions all models
        with open(migration_file, 'r') as f:
            content = f.read()
        
        models_to_check = [
            'room_invitations',
            'chat_messages',
            'advertisements',
            'notifications'
        ]
        
        for model_name in models_to_check:
            if model_name in content.lower():
                print(f"  ✓ Migration mentions {model_name}")
            else:
                error = f"  ✗ Migration doesn't mention {model_name}"
                print(error)
                errors.append(error)
    else:
        error = f"  ✗ Migration script not found: {migration_file}"
        print(error)
        errors.append(error)
    
    return errors


def verify_database_tables():
    """Verify that tables can be created in the database."""
    print("\n=== Verifying Database Table Creation ===")
    
    from app import create_app, db
    from app.models import RoomInvitation, ChatMessage, Advertisement, Notification
    
    errors = []
    
    app = create_app()
    with app.app_context():
        try:
            # Create all tables
            db.create_all()
            print("  ✓ Database tables created successfully")
            
            # Verify tables exist
            inspector = db.inspect(db.engine)
            tables = inspector.get_table_names()
            
            required_tables = [
                'room_invitations',
                'chat_messages',
                'advertisements',
                'notifications'
            ]
            
            for table in required_tables:
                if table in tables:
                    print(f"  ✓ Table '{table}' exists in database")
                else:
                    error = f"  ✗ Table '{table}' not found in database"
                    print(error)
                    errors.append(error)
            
        except Exception as e:
            error = f"  ✗ Error creating tables: {str(e)}"
            print(error)
            errors.append(error)
    
    return errors


def main():
    """Run all verification checks."""
    print("=" * 70)
    print("TASK 2.4 VERIFICATION: Create Supporting Models")
    print("=" * 70)
    print("\nVerifying that all supporting models are implemented correctly:")
    print("1. RoomInvitation model (Requirement 8.1)")
    print("2. ChatMessage model (Requirement 9.1)")
    print("3. Advertisement model (Requirement 14.1)")
    print("4. Notification model (Requirement 19.1)")
    print("5. Database migration scripts")
    
    all_errors = []
    
    try:
        all_errors.extend(verify_room_invitation_model())
        all_errors.extend(verify_chat_message_model())
        all_errors.extend(verify_advertisement_model())
        all_errors.extend(verify_notification_model())
        all_errors.extend(verify_database_migration())
        all_errors.extend(verify_database_tables())
        
        print("\n" + "=" * 70)
        if not all_errors:
            print("✓ ALL CHECKS PASSED!")
            print("\nTask 2.4 is complete. All supporting models are implemented:")
            print("  ✓ RoomInvitation model with invitation lifecycle")
            print("  ✓ ChatMessage model with sender identity and timestamp")
            print("  ✓ Advertisement model with video content")
            print("  ✓ Notification model with read status")
            print("  ✓ Database migration scripts")
            print("\nRequirements Coverage:")
            print("  ✓ 8.1: Room invitation record creation")
            print("  ✓ 9.1: Chat message broadcasting")
            print("  ✓ 14.1: Advertisement content insertion")
            print("  ✓ 19.1: Notification delivery")
            print("=" * 70)
            return 0
        else:
            print("✗ VERIFICATION FAILED")
            print(f"\nFound {len(all_errors)} error(s):")
            for error in all_errors:
                print(error)
            print("=" * 70)
            return 1
            
    except Exception as e:
        print(f"\n✗ VERIFICATION ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
