# Project Plan

## Project Name

Keyboard Disabler

## Project Description

A simple program that certain keyboard keys that deal with sending control signals to the computer to perform actions like Window switch, closing the application, etc. Keys like CTRL, ALT, WIN, RIGHT-CLICK, TAB, Fn, F1-F12 etc.

## Requirement

My son is 18 months old. I have found a few keyboard games for him where he needs to just press on any keyboard key to see an animation. This helps him learning to interact with the keyboard. But, he accidently presses keys that either close the application or switch the window or that removes the focus from the browser application running the interactive game. Hence, we need to write a program that helps disable all such keys that can give control signals that disrupt the game. 

## Project Goals

- there should be a configurable way for the application to understand which keys should be disabled.
- the application should have a way to re-enable all the disabled keys, preferably through an unlock sequence
- the application should manage state such that if it crashes, on start it should restore the last state
- application can ask for admin permissions
- application would run at startup
- application would be deployed in a separate Windows 11 23H2 user account meant for the kid

## Environment Details
- OS: Windows 11 23H2
- Python: 3.11.14
- Python Package Manager: uv (uv initiated to python version 3.11)

## Project Features

- disable certain keys of a keyboard
- re-enables them
- has an unlock sequence
