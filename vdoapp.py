import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode, ClientSettings
import av

# Title and Instructions
st.set_page_config(page_title="Simple Video Call", layout="centered")
st.title("📹 Simple Video Call")
st.markdown("Enter a room name below and click **Join Room** to start a peer-to-peer video call.")

# Room Name Input
room_name = st.text_input("Room Name", key="room_name")

# Button to join the room
if room_name:
    st.success(f"Room: {room_name}")
else:
    st.warning("Please enter a room name to continue.")

# Dummy video processor (just forwards video)
class VideoProcessor:
    def recv(self, frame: av.VideoFrame) -> av.VideoFrame:
        return frame  # just pass the video through

# Start the WebRTC streamer (bi-directional P2P video)
if room_name:
    webrtc_ctx = webrtc_streamer(
        key=room_name,
        mode=WebRtcMode.SENDRECV,
        client_settings=ClientSettings(
            media_stream_constraints={"video": True, "audio": True},
            rtc_configuration={"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]},
        ),
        video_processor_factory=VideoProcessor,
        async_processing=True,
    )

    # Connection status
    if webrtc_ctx.state.playing:
        st.success("Connected! You should see your video and the remote stream.")
    else:
        st.info("Waiting for the other peer to join...")
