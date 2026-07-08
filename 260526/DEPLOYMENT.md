# Online deployment guide for this oTree app

This project is now set up so it can be hosted online and shared through SNS such as Line.

## Recommended option: Render

1. Create a GitHub repository and push this folder.
2. Open https://render.com and create a new Web Service.
3. Connect the repository.
4. Set the following build/start settings:
   - Build Command: pip install -r requirements.txt
   - Start Command: otree prodserver1of2
5. Add environment variables:
   - SECRET_KEY: any long random string
   - OTREE_ADMIN_PASSWORD: choose a password
   - ALLOWED_HOSTS: your-render-app-name.onrender.com
6. Deploy.

## After deployment

Once the service is running, participants can access the experiment through the public URL, for example:

- https://your-render-app-name.onrender.com/room/anchor_test_room

## Notes

- Do not use localhost in the participant URL.
- For SNS sharing, the public URL is the correct one.
- For 10 participants, the room label file already contains P001 to P010.
