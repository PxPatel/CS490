#!/usr/bin/env python3
"""
Priyansh Patel - CS490 - 101
Assignment 1: Calling a RESTful API to Submit Student Information
"""

import requests
import json

def submit_student_info() -> bool:
    """
    Submits student information to the RESTful API endpoint.
    """

    # API endpoint
    url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"
    
    # Student information
    student_data = {
        "UCID": "psp25",
        "first_name": "Priyansh",
        "last_name": "Patel",
        "github_username": "PxPatel",
        "discord_username": "dounome",
        "favorite_cartoon": "Adventure Time",
        "favorite_language": "Python",
        "movie_or_game_or_book": "The Martian",
        "section": "101"
    }
    
    # Headers for the request
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        print("Submitting student information...")
        print(f"Sending data: {json.dumps(student_data, indent=2)}")
        
        # Send POST request to the API
        response = requests.post(url, json=student_data, headers=headers)
        
        # Print response status and body
        print(f"\nStatus Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        # Check if request was successful
        if response.status_code == 200:
            print("\nStudent information submitted successfully!")
            return True
        else:
            print(f"\nFailed to submit information. Status code: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        return False

def get_student_info(ucid, section="101") -> bool:
    """
    Retrieves student information using GET request.
    """
    
    url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"
    
    # Query parameters for GET request
    params = {
        "UCID": ucid,
        "section": section
    }
    
    try:
        print(f"Retrieving information for UCID: {ucid}")
        
        response = requests.get(url, params=params)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("Information retrieved successfully!")
            return True
        else:
            print(f"Failed to retrieve information. Status code: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"Error occurred: {e}")
        return False

def delete_student_info(ucid, section="101") -> bool:
    """
    Deletes student information using DELETE request.
    """
    
    url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"
    
    # Query parameters for DELETE request
    params = {
        "UCID": ucid,
        "section": section
    }
    
    try:
        print(f"Deleting information for UCID: {ucid}")
        
        response = requests.delete(url, params=params)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("Information deleted successfully!")
            return True
        else:
            print(f"Failed to delete information. Status code: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"Error occurred: {e}")
        return False

if __name__ == "__main__":
    submit_student_info()
    # get_student_info("psp25")
    # delete_student_info("psp25")
