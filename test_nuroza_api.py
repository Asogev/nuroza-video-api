from nuroza import NuroClient, AuthenticationError, InsufficientCreditsError, APIError
                                                                                                      
client = NuroClient(api_key="nuro_sk_ ...")  # paste your API key here                                   
                                                                                                      
try:                                                                                                
    print("Generating video, please wait...")
                                                                                                      
    video = client.videos.create(
          title="Explanation of How Shazam Works",
          objectives="Provide a rich and comprehensive explanation of how the app Shazam works, i.e., how it can identify the song playing. Do not assume prior technical knowledge.",                                                                                             
          level="University Level",                                                                        
          duration="3-5 minutes",                                                                     
          tone="friendly and encouraging"                                                            
      )
                                                                                                      
    print(f"Done!")                                                                                 
    print(f"Video URL      : {video.video_url}")
    print(f"Duration       : {video.duration_minutes:.2f} mins")                                    
    print(f"Session ID     : {video.session_id}")                                                   
   
except AuthenticationError:                                                                         
    print("Invalid API key — check your dashboard.")
except InsufficientCreditsError:                                                                    
    print("Not enough minutes — top up your account.")
except APIError as e:                                                                               
    print(f"Something went wrong: {e}")

