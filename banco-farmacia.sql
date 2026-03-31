CREATE TABLE farmacia 
( 
    idfarmacia INT PRIMARY KEY,  
    tel_farmacia VARCHAR(20),  
    nome_farmacia VARCHAR(100),  
    end_farmacia VARCHAR(200),  
    cnpj_farmacia VARCHAR(20) UNIQUE  
); 

CREATE TABLE produto 
( 
    cod_produto INT PRIMARY KEY,  
    qtd_produto INT,  
    valor_produto DECIMAL(10,2),  
    idfarmacia INT,  
    FOREIGN KEY (idfarmacia) REFERENCES farmacia (idfarmacia)  
); 

CREATE TABLE farmaceutico 
( 
    RG_farmaceutico VARCHAR(20) PRIMARY KEY,  
    nome_farmaceutico VARCHAR(100),  
    idfarmacia INT,  
    FOREIGN KEY (idfarmacia) REFERENCES farmacia (idfarmacia)  
); 
