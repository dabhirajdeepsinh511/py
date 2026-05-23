<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>EduAssist Offline</title>
  <style>
    body { font-family: Arial, sans-serif; margin:0; display:flex; }
    nav { position:fixed; top:0; left:0; right:0; background:#333; color:#fff; padding:10px; }
    nav h1 { display:inline; margin:0; }
    nav button { float:right; }
    #sidebar { width:200px; background:#f4f4f4; padding:20px; margin-top:50px; }
    #sidebar button { display:block; margin:10px 0; width:100%; }
    #main { flex:1; padding:20px; margin-top:50px; }
    .question { margin:10px 0; padding:10px; border:1px solid #ccc; }
    .correct { color:green; font-weight:bold; }
    #chat { position:fixed; bottom:0; left:200px; right:0; background:#eee; padding:10px; }
  </style>
</head>
<body>
  <nav>
    <h1>EduAssist</h1>
    <button>Sign In</button>
  </nav>
  <div id="sidebar">
    <button onclick="showMode('input')">Input Mode</button>
    <button onclick="showMode('mcq')">MCQ Mode</button>
    <button onclick="showMode('marks')">Marks Mode</button>
    <button onclick="showMode('edit')">Edit Mode</button>
    <button onclick="showMode('output')">Output Mode</button>
  </div>
  <div id="main">
    <div id="inputMode" class="mode">
      <h2>Input Mode</h2>
      <textarea id="inputText" rows="6" cols="60" placeholder="Paste text here..."></textarea><br>
      <button onclick="generateMCQs()">Generate MCQs</button>
    </div>
    <div id="mcqMode" class="mode" style="display:none;">
      <h2>MCQ Builder</h2>
      <div id="mcqList"></div>
    </div>
    <div id="marksMode" class="mode" style="display:none;">
      <h2>Marks Allocation</h2>
      <button onclick="allocate(35)">35 Marks</button>
      <button onclick="allocate(50)">50 Marks</button>
      <button onclick="allocate(100)">100 Marks</button>
      <div id="marksSummary"></div>
    </div>
    <div id="editMode" class="mode" style="display:none;">
      <h2>Edit Mode</h2>
      <button onclick="shuffleQuestions()">Shuffle</button>
      <button onclick="removeLast()">Remove Last</button>
      <button onclick="addDummy()">Add Dummy</button>
      <div id="editSummary"></div>
    </div>
    <div id="outputMode" class="mode" style="display:none;">
      <h2>Output Mode</h2>
      <button onclick="exportQuestionPaper()">Download Question Paper</button>
      <button onclick="exportAnswerKey()">Download Answer Key</button>
      <div id="preview"></div>
    </div>
  </div>
  <div id="chat">
    <input id="chatInput" placeholder="Ask EduAssist..." style="width:80%;">
    <button onclick="chat()">Send</button>
    <div id="chatLog"></div>
  </div>

  <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
  <script>
    let questions = [];

    function showMode(mode) {
      document.querySelectorAll('.mode').forEach(m => m.style.display='none');
      document.getElementById(mode+'Mode').style.display='block';
    }

    function generateMCQs() {
      const text = document.getElementById('inputText').value;
      const sentences = text.split('.').filter(s=>s.trim().length>5);
      questions = sentences.map(s => {
        const words = s.trim().split(' ');
        const keyword = words[Math.floor(Math.random()*words.length)];
        return {
          question: s.replace(keyword, "_____"),
          options: [keyword, "Option A", "Option B", "Option C"],
          correct: keyword,
          marks: 1
        };
      });
      renderMCQs();
      showMode('mcq');
    }

    function renderMCQs() {
      const div = document.getElementById('mcqList');
      div.innerHTML='';
      questions.forEach((q,i)=>{
        div.innerHTML += `<div class="question">${i+1}. ${q.question}<br>
          ${q.options.map((opt,j)=>`<span class="${opt===q.correct?'correct':''}">${String.fromCharCode(65+j)}. ${opt}</span>`).join('<br>')}
          <br><em>${q.marks} mark(s)</em></div>`;
      });
    }

    function allocate(total) {
      const per = Math.floor(total/questions.length);
      questions = questions.map(q=>({...q, marks:per}));
      document.getElementById('marksSummary').innerText=`Allocated ${per} marks per question for total ${total}`;
      renderMCQs();
    }

    function shuffleQuestions() {
      questions.sort(()=>Math.random()-0.5);
      document.getElementById('editSummary').innerText="Questions shuffled.";
      renderMCQs();
    }

    function removeLast() {
      questions.pop();
      document.getElementById('editSummary').innerText="Removed last question.";
      renderMCQs();
    }

    function addDummy() {
      questions.push({question:"Dummy question?", options:["Yes","No","Maybe","N/A"], correct:"Yes", marks:1});
      document.getElementById('editSummary').innerText="Added dummy question.";
      renderMCQs();
    }

    function exportQuestionPaper() {
      const { jsPDF } = window.jspdf;
      const doc = new jsPDF();
      doc.text("Question Paper",10,10);
      questions.forEach((q,i)=>{
        doc.text(`${i+1}. ${q.question} (${q.marks} marks)`,10,20+i*20);
        q.options.forEach((opt,j)=>{
          doc.text(`   ${String.fromCharCode(65+j)}. ${opt}`,15,25+i*20+j*5);
        });
      });
      doc.save("QuestionPaper.pdf");
    }

    function exportAnswerKey() {
      const { jsPDF } = window.jspdf;
      const doc = new jsPDF();
      doc.text("Answer Key",10,10);
      questions.forEach((q,i)=>{
        doc.text(`${i+1}. ${q.correct} (${q.marks} marks)`,10,20+i*10);
      });
      doc.save("AnswerKey.pdf");
    }

    function chat() {
      const input = document.getElementById('chatInput').value;
      document.getElementById('chatLog').innerHTML += `<div>Teacher: ${input}</div>`;
      document.getElementById('chatLog').innerHTML += `<div>EduAssist: Offline mode active. Use sidebar to generate/edit/export.</div>`;
      document.getElementById('chatInput').value='';
    }
  </script>
</body>
</html>