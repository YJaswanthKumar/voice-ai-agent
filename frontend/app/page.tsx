"use client";

import { useRef, useState } from "react";

type Message = {

  transcript: string;

  response: string;
};

export default function Home() {

  const mediaRecorderRef =
    useRef<MediaRecorder | null>(null);

  const audioChunksRef =
    useRef<Blob[]>([]);

  const [recording, setRecording] =
    useState(false);

  const [messages, setMessages] =
    useState<Message[]>([]);

  // =====================================
  // TEXT TO SPEECH
  // =====================================

  function speakText(text: string) {

    const speech =
      new SpeechSynthesisUtterance(text);

    speech.lang = "en-US";

    window.speechSynthesis.speak(
      speech
    );
  }

  // =====================================
  // START RECORDING
  // =====================================

  async function startRecording() {

    try {

      const stream =
        await navigator.mediaDevices
          .getUserMedia({
            audio: true
          });

      console.log(
        "Microphone granted"
      );

      audioChunksRef.current = [];

      const mediaRecorder =
        new MediaRecorder(stream);

      mediaRecorderRef.current =
        mediaRecorder;

      mediaRecorder.ondataavailable =
        (event) => {

          if (
            event.data.size > 0
          ) {

            audioChunksRef.current.push(
              event.data
            );

            console.log(
              "Chunk collected"
            );
          }
        };

      mediaRecorder.onstop =
        async () => {

          console.log(
            "Recording stopped"
          );

          const audioBlob =
            new Blob(

              audioChunksRef.current,

              {
                type:
                "audio/webm"
              }
            );

          const arrayBuffer =
            await audioBlob
              .arrayBuffer();

          const websocket =
            new WebSocket(
              "ws://127.0.0.1:8000/audio"
            );

          websocket.binaryType =
            "arraybuffer";

          websocket.onopen = () => {

            console.log(
              "WebSocket connected"
            );

            websocket.send(
              arrayBuffer
            );

            console.log(
              "Audio blob sent"
            );
          };

          websocket.onmessage =
            (event) => {

              console.log(
                "Backend response:",
                event.data
              );

              const data =
                JSON.parse(
                  event.data
                );

              setMessages(prev => [

                ...prev,

                {
                  transcript:
                    data.transcript,

                  response:
                    data.response
                }
              ]);

              speakText(
                data.response
              );

              websocket.close();
            };

          websocket.onerror =
            (error) => {

              console.error(
                "WebSocket error:",
                error
              );
            };
        };

      mediaRecorder.start();

      setRecording(true);

      console.log(
        "Recording started"
      );

    } catch (error) {

      console.error(
        "Microphone error:",
        error
      );
    }
  }

  // =====================================
  // STOP RECORDING
  // =====================================

  function stopRecording() {

    mediaRecorderRef.current?.stop();

    setRecording(false);
  }

  // =====================================
  // UI
  // =====================================

  return (

    <main
      className="
        min-h-screen
        bg-gray-100
        flex
        items-center
        justify-center
        p-6
      "
    >

      <div
        className="
          w-full
          max-w-3xl
          bg-white
          rounded-3xl
          shadow-xl
          p-8
        "
      >

        <div className="mb-8">

          <h1
            className="
              text-4xl
              font-bold
              text-black
              mb-2
            "
          >
            Voice AI Agent
          </h1>

          <p
            className="
              text-gray-500
            "
          >
            Real-Time Multilingual
            Clinical Appointment Assistant
          </p>

        </div>

        <div className="mb-6">

          <button

            onClick={
              recording
                ? stopRecording
                : startRecording
            }

            className={`
              px-6
              py-4
              rounded-2xl
              text-white
              font-semibold
              transition-all
              duration-200
              shadow-lg
              ${
                recording
                  ? "bg-red-500 hover:bg-red-600"
                  : "bg-black hover:bg-gray-800"
              }
            `}
          >

            {
              recording
                ? "● Recording..."
                : "🎤 Start Conversation"
            }

          </button>

        </div>

        <div
          className="
            space-y-4
            max-h-[500px]
            overflow-y-auto
          "
        >

          {
            messages.length === 0 && (

              <div
                className="
                  text-gray-400
                  text-center
                  mt-20
                "
              >

                Start speaking to interact
                with the AI assistant.

              </div>
            )
          }

          {
            messages.map(
              (
                message,
                index
              ) => (

                <div
                  key={index}
                  className="
                    space-y-3
                  "
                >

                  {/* USER */}

                  <div
                    className="
                      flex
                      justify-end
                    "
                  >

                    <div
                      className="
                        bg-black
                        text-white
                        px-5
                        py-3
                        rounded-2xl
                        max-w-[75%]
                      "
                    >

                      <p
                        className="
                          text-sm
                          opacity-70
                          mb-1
                        "
                      >
                        You
                      </p>

                      <p>
                        {
                          message.transcript
                        }
                      </p>

                    </div>

                  </div>

                  {/* AI */}

                  <div
                    className="
                      flex
                      justify-start
                    "
                  >

                    <div
                      className="
                        bg-gray-200
                        text-black
                        px-5
                        py-3
                        rounded-2xl
                        max-w-[75%]
                      "
                    >

                      <p
                        className="
                          text-sm
                          opacity-60
                          mb-1
                        "
                      >
                        AI Assistant
                      </p>

                      <p>
                        {
                          message.response
                        }
                      </p>

                    </div>

                  </div>

                </div>
              )
            )
          }

        </div>

      </div>

    </main>
  );
}