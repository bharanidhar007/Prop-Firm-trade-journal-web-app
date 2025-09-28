import React from 'react';
export default function Landing() {
  return (
    <div>
      <h3>Landing Page</h3>
      <p>Placeholder landing content. Replace with your Figma content.</p>
      <section style={{display:'flex', gap:20, flexWrap:'wrap'}}>
        <div style={{flex:'1 1 300px', border:'1px solid #eee', padding:12, borderRadius:8}}>Feature card 1</div>
        <div style={{flex:'1 1 300px', border:'1px solid #eee', padding:12, borderRadius:8}}>Feature card 2</div>
        <div style={{flex:'1 1 300px', border:'1px solid #eee', padding:12, borderRadius:8}}>Feature card 3</div>
      </section>
    </div>
  )
}
