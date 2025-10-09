const t_btn=document.getElementById('toggle_btn')
const v_img=document.getElementById('v_img')
const nxt_btn = document.getElementById('nxt_btn');
const inpt= document.getElementById('inpt');

t_btn.addEventListener('click',()=>{
    fetch('/toggle_video',{method:'POST'})
    .then(response => response.json())
    .then(data=>{
            if(data.running){
                v_img.src="/video";
                inpt.style.display='none';
                nxt_btn.style.display='none';
            }
            else{
                v_img.src="";
                inpt.style.display='block';
                nxt_btn.style.display='block';
                t_btn.style.display='none';
            }
        });
});

nxt_btn.addEventListener('click',()=>{
    const email = inpt.value.trim();
    if (!email) {
        alert("Please enter a email");
        return;
    }
    fetch('/email', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify({email: email})
    })
    .then(response => response.json())
    .then(data => {
        alert("Email set to: " + data.email);
    });
    inpt.value='';
    t_btn.style.display='block';
});