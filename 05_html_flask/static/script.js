form=document.getElementById('getdata');
form.addEventListener('submit',async function(e)
{
    e.preventDefault();
    const name=document.getElementById('name').value.trim()
    const age=parseInt(document.getElementById('age').value)
    if (!name || age<=0)
    {
        alert("Please enter valid name and age");return;
    }
    try
    {    
        const response=await fetch(`./${name}/${age}`,
            {
                method:"POST",
                headers:{"Content-Type":"application/json"},
                body:JSON.stringify({name:name,age:age})
            });
        const result=await response.json();
        if (!response.ok)
        {
            alert(result.message);
            return ;
        }
        const paragraph=document.getElementById("result");
        paragraph.textContent=result.message;

    }
    catch(error)
    {
        alert(`Error! ${error}`)
    }
})