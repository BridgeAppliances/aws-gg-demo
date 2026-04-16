import { useEffect, useState } from 'react'
import './App.css'
import { get } from './utils/pythonServer';

function App() {
  const [hostname, setHostname] = useState('');
  const [isLoading, setIsLoading] = useState(true);

  // const [cpuTemp, setCpuTemp] = useState(null);

  useEffect(() => {
    const fetchHostname = async () => {
      try {
        const response = await get('hostname');
        setHostname(response.hostname);
      } catch (error) {
        console.error('Error fetching hostname:', error);
      } finally {
        setIsLoading(false);
      }
    };

    fetchHostname();
  }, []);

  // const handleCPUTempCheck = async () => {
  //   try {
  //     const response = await get('cpu-temp');
  //     setCpuTemp(response.cpu_temp_c);
  //   } catch (error) {
  //     console.error('Error fetching CPU temperature:', error);
  //   }
  // }

  return (
    <>
        <div> 
          <h1>Pi Demo React UI</h1>
        </div>
        <div>
          {isLoading ? <p>Loading...</p> :
          <h3>Device: {hostname || 'Unknown'}</h3>}
          {/* <h4>CPU Temperature: {cpuTemp !== null ? `${cpuTemp}°C` : '--'}</h4>
          <button onClick={handleCPUTempCheck}>Check CPU Temperature</button> */}
        </div>
    </>
  )
}

export default App
