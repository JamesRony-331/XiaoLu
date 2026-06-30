package com.working.demo.entity.vo.PublicVO;
import com.working.demo.entity.vo.user.UserVO;
import lombok.Data;

@Data
public class LoginVO {
    private String token;

    private UserVO user;
}