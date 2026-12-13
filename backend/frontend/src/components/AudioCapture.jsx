import React, { useEffect, useRef, useState } from 'react';

const AudioCapture = ({ active, onMetrics }) => {
  const [isRecording, setIsRecording] = useState(false);
  const wsRef = useRef(null);
  const audioContextRef = useRef(null);
  const processorRef = useRef(null);
  const inputRef = useRef(null);

  useEffect(() => {
    if (active) {
      startCapture();
    } else {
      stopCapture();
    }
    return () => stopCapture();
  }, [active]);

  const startCapture = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      setIsRecording(true);

      // Connect WS
      const ws = new WebSocket('ws://localhost:8000/ws/audio');
      wsRef.current = ws;

      ws.onmessage = (event) => {
        if (onMetrics) {
          onMetrics(JSON.parse(event.data));
        }
      };

      const audioContext = new (window.AudioContext || window.webkitAudioContext)({
        sampleRate: 16000,
      });
      audioContextRef.current = audioContext;

      const input = audioContext.createMediaStreamSource(stream);
      inputRef.current = input;

      const processor = audioContext.createScriptProcessor(4096, 1, 1);
      processorRef.current = processor;

      processor.onaudioprocess = (e) => {
        if (ws.readyState === WebSocket.OPEN) {
          const floatData = e.inputBuffer.getChannelData(0);
          const int16Data = new Int16Array(floatData.length);
          for (let i = 0; i < floatData.length; i++) {
            int16Data[i] = Math.max(-1, Math.min(1, floatData[i])) * 32767;
          }
          ws.send(int16Data.buffer);
        }
      };

      input.connect(processor);
      processor.connect(audioContext.destination);
    } catch (err) {
      console.error('Error capturing audio:', err);
      setIsRecording(false);
    }
  };

  const stopCapture = () => {
    if (processorRef.current) {
      processorRef.current.disconnect();
      processorRef.current = null;
    }
    if (inputRef.current) {
      inputRef.current.disconnect();
      inputRef.current = null;
    }
    if (audioContextRef.current) {
      audioContextRef.current.close();
      audioContextRef.current = null;
    }
    if (wsRef.current) {
      wsRef.current.close();
      wsRef.current = null;
    }
    setIsRecording(false);
  };

  return (
    <div className="audio-capture-status">
      <span>{isRecording ? 'Microphone Active' : 'Microphone Idle'}</span>
    </div>
  );
};

export default AudioCapture;