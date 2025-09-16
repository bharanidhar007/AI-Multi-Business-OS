import Link from 'next/link'
export default function Home(){
  return (
    <main style={{padding:40,fontFamily:'Arial'}}>
      <h1>AI Business OS - Frontend (MVP)</h1>
      <p>Starter UI. Connect to backend at <code>/api</code></p>
      <ul>
        <li><a href='http://localhost:8000/health'>Backend Health</a></li>
      </ul>
    </main>
  )
}
