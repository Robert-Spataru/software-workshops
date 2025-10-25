#!/usr/bin/env python3

import asyncio
import os
from mavsdk import System
from camera import Video
from mavsdk.gimbal import (GimbalMode, ControlMode)
import time
from pid import *


async def point_gimbal_down(drone):
    print("Pointing camera gimbal straight down")
    await drone.gimbal.take_control(ControlMode.PRIMARY)
    await drone.gimbal.set_mode(GimbalMode.YAW_LOCK)
    await drone.gimbal.set_pitch_and_yaw(-90,0)
    await asyncio.sleep(5)

async def run():
    # Define drone and connect to it
    drone = System()
    await drone.connect(system_address="udp://:14540")

    # Wait for connection
    print("Waiting for drone to connect...")
    async for state in drone.core.connection_state():
        if state.is_connected:
            print("-- Connected to drone!")
            break
    """
    Rest of routine is up to you.
    """
    
    # # take initial picture so that there is an intial target
    camera = Video()

    # arm drone
    await drone.action.arm()
    
    # takeoff
    await drone.action.takeoff()
    # point gimbal down
    await drone.gimbal.take_control(ControlMode.PRIMARY)
    await drone.gimbal.set_mode(GimbalMode.YAW_LOCK)
    await drone.gimbal.set_pitch_and_yaw(-90,0)
    await asyncio.sleep(5)
    
    target = camera.frame()
    image_size = target.shape
    drone = (image_size[0], image_size[1])
    # instantiate pid 
    pid = PID(1, 0, 0.1, target)
    
    # while (|drone-circle| > 5) where drone is center of image and 5 is in pixels
    start = time.time()
    while(np.abs(drone - target) > 5):
        # take pic
        target = camera.frame()
        end = time.time()
        dt = end - start
        start = end
        # update PID
        amt = pid.update(target, dt)
        
        # convert from m/s to pixels/m
        velocity = amt * 

    await drone.action.land()

if __name__ == "__main__":
    asyncio.run(run())
