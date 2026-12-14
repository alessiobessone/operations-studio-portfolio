import{execFileSync}from'node:child_process';
const git=(...args)=>execFileSync('git',args,{encoding:'utf8'}).trim();const refs=git('for-each-ref','--format=%(objectname)','refs/heads','refs/remotes').split('\n').filter(Boolean),commits=[...new Set(git('rev-list',...refs).split('\n'))];const violations=[];
for(const sha of commits){const fields=git('show','-s','--format=%ae%n%ce',sha).split('\n');if(fields.some(email=>!email.endsWith('@users.noreply.github.com')))violations.push({commit:sha,rule:'non-private-attribution'});}
const report={reachableBranchCommits:commits.length,violations,scope:'Advertised local and remote branch histories; excludes caches, old PR refs and third-party copies.'};console.log(JSON.stringify(report));if(violations.length)process.exitCode=1;
